from datetime import datetime, date
from io import BytesIO

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy import func
from sqlalchemy.orm import Session
from openpyxl import Workbook
from openpyxl.styles import Font

from app.database import get_db
from app import models, security


router = APIRouter(prefix="/supervisor", tags=["supervisor"])


@router.get("/dias")
def listado_dias(
        db: Session = Depends(get_db),
        supervisor: models.Supervisor = Depends(security.get_supervisor_actual),
):
    dias = db.query(func.distinct(models.FranjaReporte.fecha_turno)).order_by(
        models.FranjaReporte.fecha_turno.desc()
    ).all()
    return [{"fecha": d[0].isoformat()} for d in dias]


@router.get("/dias/{fecha}/horas")
def listado_horas(
        fecha: date,
        hora: str,
        db: Session = Depends(get_db),
        supervisor: models.Supervisor = Depends(security.get_supervisor_actual),
):
    horas = db.query(models.FranjaReporte).filter(
        models.FranjaReporte.fecha_turno == fecha
    ).distinct().order_by(models.FranjaReporte.hora_programada).all()
    return [{"hora": h[0].strftime("%H:%M")} for h in horas]


@router.get("dias/{fecha}/horas/{hora}/unidades")
def listado_unidades_por_hora(
        fecha: date,
        hora: str,
        db:Session = Depends(get_db),
        supervisor: models.Supervisor = Depends(security.get_supervisor_actual),
):
    momento = datetime.combine(fecha, datetime.strptime(hora, "%H:%M").time())
    franjas = db.query(models.FranjaReporte).filter(
        models.FranjaReporte.hora_programada == momento
    ).all()
    return [
        {
            "unidad_id": f.unidad_id,
            "nombre_unidad": f.unidad.nombre,
            "nombre_centro_medico": f.unidad.centro_medico.nombre,
            "estado": f.estado,
        }
        for f in franjas
    ]


def construir_relacion_del_dia(fecha: date, db: Session):
    franjas = db.query(models.FranjaReporte).filter(
        models.FranjaReporte.fecha_turno == fecha
    ).order_by(models.FranjaReporte.hora_programada, models.FranjaReporte.unidad_id).all()

    filas = []
    for f in franjas:
        estado_texto = (
            "Reportado" if f.estado == models.EstadoReporte.reportado
            else "No Reportado" if f.estado == models.EstadoReporte.no_reportado
            else "Pendiente"
        )
        filas.append({
            "hora": f.hora_programada.strftime("%H:%M"),
            "unidad": f.unidad.nombre,
            "centro_medico": f.centro_medico.nombre,
            "estado": estado_texto,
        })
    return filas


@router.get("/dias/{fecha}/excel")
def descargar_excel_dia(
    fecha: date,
    db: Session = Depends(get_db),
    supervisor: models.Supervisor = Depends(security.get_supervisor_actual),
):
    filas = construir_relacion_del_dia(fecha, db)
    if not filas:
        raise HTTPException(404, "No hay datos para esa fecha")

    wb = Workbook()
    ws = wb.active
    ws.title = "Reportes del día"

    ws.append([f"Relación de reportes - {fecha.strftime('%d/%m/%Y')}"])
    ws.append([])
    ws.append(["Hora", "Unidad", "Centro Médico", "Estado"])

    for fila in filas:
        ws.append([fila["hora"], fila["unidad"], fila["centro_medico"], fila["estado"]])

    total = len(filas)
    reportados = sum(1 for f in filas if f["estado"] == "Reportado")
    no_reportados = sum(1 for f in filas if f["estado"] == "No Reportado")
    pendientes = total - reportados - no_reportados
    cumplimiento = (reportados / total * 100) if total > 0 else 0

    ws.append([])
    ws.append(["RESUMEN"])
    ws.append(["Total de rondas esperadas", total])
    ws.append(["Rondas reportadas", reportados])
    ws.append(["Rondas no reportadas", no_reportados])
    ws.append(["Rondas pendientes", pendientes])
    ws.append(["% de cumplimiento", f"{cumplimiento:.2f}%"])

    fila_resumen_titulo = len(filas) + 5
    for fila_idx in (1, 3, fila_resumen_titulo):
        for celda in ws[fila_idx]:
            celda.font = Font(bold=True)

    for col in ws.columns:
        valores = [str(c.value) for c in col if c.value is not None]
        if valores:
            ws.column_dimensions[col[0].column_letter].width = max(len(v) for v in valores) + 4

    buffer = BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    nombre_archivo = f"reportes_{fecha.isoformat()}.xlsx"
    return StreamingResponse(
        buffer,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={nombre_archivo}"},
    )