from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.orm import Session
import models
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="STIVEN GRIJALBA - API Premium")
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/videos", StaticFiles(directory="videos"), name="videos")

DEMO_ADMIN_TOKEN = "grijalba2026"

def seed(db: Session):
    if db.query(models.TreatmentDB).count(): return
    data = [
        dict(slug="hifu-facial", name="HIFU Facial", category="Rejuvenecimiento",
             tagline="Reafirma, levanta y rejuvenece tu rostro sin cirugía",
             description="Lifting no quirúrgico que trabaja en profundidad para tensar la piel y devolver el contorno facial.",
             objective="Reposicionar tejidos y estimular colágeno sin bisturí.",
             technology="Ultrasonido focalizado de alta intensidad (HIFU).",
             benefits=["Efecto lifting sin bisturí","Mejora la firmeza y elasticidad","Reduce arrugas y flacidez","Resultados visibles desde la primera sesión"],
             indications="Flacidez leve a moderada en rostro y cuello.",
             considerations="No sustituye una cirugía; los resultados varían según cada paciente.",
             faq=[{"q":"¿Duele?","a":"Suele ser tolerable; se maneja con anestesia tópica."},{"q":"¿Cuánto dura el efecto?","a":"Depende del paciente; se planifican sesiones de mantenimiento."}],
             image="/static/01_HIFU_Facial.png"),
        dict(slug="laser-co2-fraccionado", name="Láser CO2 Fraccionado", category="Rejuvenecimiento",
             tagline="Renueva tu piel, revela una versión más joven",
             description="Renovación cutánea que mejora textura, manchas y cicatrices con recuperación rápida.",
             objective="Reprogramar la piel para un aspecto más uniforme y luminoso.",
             technology="Láser CO2 fraccionado.",
             benefits=["Mejora la textura y calidad de la piel","Reduce arrugas y líneas de expresión","Minimiza poros y cicatrices","Trata manchas y lesiones pigmentarias","Estimula la producción de colágeno"],
             indications="Envejecimiento cutáneo, cicatrices, poros dilatados, manchas.",
             considerations="Requiere fotoprotección estricta posterior.",
             faq=[{"q":"¿Hay recuperación?","a":"Es rápida; enrojecimiento los primeros días."},{"q":"¿Cuántas sesiones?","a":"Se define en la valoración médica."}],
             image="/static/02_Laser_CO2_Fraccionado.png"),
        dict(slug="laser-ndyag", name="Láser Nd:YAG", category="Piel y Pigmentación",
             tagline="Recupera la uniformidad de tu piel",
             description="Tecnología avanzada para una piel más uniforme, tratamiento de pigmentos y remoción de tatuajes.",
             objective="Eliminar pigmentaciones y mejorar la uniformidad cutánea.",
             technology="Láser Nd:YAG.",
             benefits=["Elimina manchas y pigmentaciones","Remueve tatuajes","Mejora la textura y calidad de la piel","Estimula la producción de colágeno"],
             indications="Melasma, léntigos, tatuajes, lesiones pigmentarias.",
             considerations="Seguro, efectivo y mínimamente invasivo; requiere valoración de fototipo.",
             faq=[{"q":"¿Sirve para tatuajes?","a":"Sí, es una de sus aplicaciones."},{"q":"¿Duele?","a":"Molestia leve; se maneja en consulta."}],
             image="/static/03_Laser_NdYAG.png"),
        dict(slug="armonizacion-facial", name="Armonización Facial", category="Armonización",
             tagline="El balance que tu rostro necesita",
             description="Diseño de labios y mentón con criterio médico para resaltar tu esencia de forma natural.",
             objective="Equilibrar proporciones faciales sin perder naturalidad.",
             technology="Rellenos de ácido hialurónico (según indicación médica).",
             benefits=["Definición de labios","Proyección y perfilado de mentón","Equilibrio de facciones","Resultado natural"],
             indications="Desequilibrio de proporciones faciales, labios finos, mentón retraído.",
             considerations="No se garantizan resultados idénticos; el objetivo es armonía, no cambio de identidad.",
             faq=[{"q":"¿Se ve natural?","a":"El criterio médico busca equilibrio, no exceso."},{"q":"¿Cuánto dura?","a":"Variable según producto y metabolismo."}],
             image="/static/04_Armonizacion_Facial.png"),
        dict(slug="caida-de-cabello", name="Tratamiento de Caída de Cabello", category="Capilar",
             tagline="Recupera la densidad y fuerza de tu cabello",
             description="Enfoque médico para frenar la caída progresiva y estimular el folículo piloso.",
             objective="Detener la caída y aumentar la densidad capilar.",
             technology="A CONFIRMAR POR EL CLIENTE.",
             benefits=["Frena la caída progresiva","Estimula el folículo piloso","Mejora la densidad capilar","Fortalece el cabello existente"],
             indications="Efluvio, alopecia androgenética, cabello debilitado.",
             considerations="Requiere diagnóstico previo.",
             faq=[{"q":"¿Necesito estudio previo?","a":"Sí, la valoración define el protocolo."},{"q":"¿Cuándo veo resultados?","a":"Progresivos; se planifican sesiones."}],
             image="/static/05_Tratamiento_Caida_de_Cabello.png"),
        dict(slug="rejuvenecimiento-integral", name="Programa de Rejuvenecimiento Integral", category="Antiaging",
             tagline="La ciencia de rejuvenecer, el arte de resaltar tu esencia",
             description="Protocolo personalizado que combina tecnologías de la clínica según tu diagnóstico.",
             objective="Plan antienvejecimiento global con criterio médico.",
             technology="Combinación de HIFU, láser y armonización según indicación.",
             benefits=["Plan 100% personalizado","Visión global del rostro","Piel más firme y luminosa","Seguimiento médico continuo"],
             indications="Pacientes que buscan un plan integral.",
             considerations="Se construye tras la valoración.",
             faq=[{"q":"¿Es un solo procedimiento?","a":"No, es un plan combinado."},{"q":"¿Cómo empiezo?","a":"Agendando una valoración médica."}],
             image="/static/06_Programa_Rejuvenecimiento_Integral.png"),
    ]
    db.add_all([models.TreatmentDB(**d) for d in data])
    db.commit()

@app.on_event("startup")
def startup():
    db = next(get_db())
    seed(db)
    db.close()

@app.get("/api/treatments", response_model=list[models.Treatment])
def list_treatments(db: Session = Depends(get_db)):
    return db.query(models.TreatmentDB).all()

@app.get("/api/treatments/{slug}", response_model=models.Treatment)
def get_treatment(slug: str, db: Session = Depends(get_db)):
    t = db.query(models.TreatmentDB).filter(models.TreatmentDB.slug == slug).first()
    if not t: raise HTTPException(404)
    return t

@app.post("/api/contact")
def create_lead(lead: models.LeadCreate, db: Session = Depends(get_db)):
    db.add(models.LeadDB(**lead.model_dump()))
    db.commit()
    return {"status":"success","message":"Solicitud recibida. El equipo del Dr. Grijalba te contactará."}

@app.get("/api/leads")
def list_leads(request: Request, db: Session = Depends(get_db)):
    if request.query_params.get("token") != DEMO_ADMIN_TOKEN:
        return JSONResponse({"error":"No autorizado"}, status_code=403)
    return db.query(models.LeadDB).all()

@app.get("/")
def home(): return FileResponse("templates/index.html")

@app.get("/admin")
def admin(): return FileResponse("templates/admin.html")