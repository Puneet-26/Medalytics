from fastapi import APIRouter, Request, Form, Depends
from fastapi.templating import Jinja2Templates
import datetime
from backend.app.diabetes.route import diabetes_predict, DiabetesInput
from backend.app.lung.route import lung_predict, LungInput
from backend.app.kidney.route import kidney_predict, KidneyInput
from backend.app.common.ai_service import get_dietary_suggestions
from backend.app.auth.middleware import user_context
from backend.app.auth.decorators import login_required
from backend.database.mongo import get_db

router = APIRouter()
templates = Jinja2Templates(directory="frontend/templates")
templates.context_processors.append(user_context)

@router.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.get("/diagnostics")
async def diagnostics_center(request: Request):
    return templates.TemplateResponse("diagnostics_center.html", {"request": request})

@router.get("/personal-dashboard")
async def personal_dashboard(request: Request, db = Depends(get_db)):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Authentication required", status_code=303)
        
    user_email = request.state.user["sub"]
    db_user = db["users"].find_one({"email": user_email})
    
    if not db_user:
        return RedirectResponse(url="/auth/login?error=Account not found", status_code=303)
    
    # Get user's assessment history, newest first
    try:
        # Pymongo: find and sort
        history = list(db["assessments"].find(
            {"user_email": user_email}
        ).sort("created_at", -1))
        
        return templates.TemplateResponse("user_dashboard.html", {
            "request": request,
            "history": history,
            "user_profile": db_user
        })
    except Exception as e:
        print(f"Dashboard Error: {e}")
        return templates.TemplateResponse("user_dashboard.html", {
            "request": request,
            "history": [],
            "user_profile": db_user,
            "error": "Error loading history"
        })

@router.get("/about")
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request, "current_year": datetime.datetime.now().year})

# Diabetes Web Routes
@router.get("/risk-test")
async def diabetes_form(request: Request):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Authentication required", status_code=303)
    return templates.TemplateResponse("risk_test.html", {"request": request})

@router.post("/risk-test")
async def diabetes_process(
    request: Request,
    age: int = Form(...),
    gender: str = Form(...),
    height: float = Form(...),
    weight: float = Form(...),
    physical_activity_level: str = Form(...),
    diet_quality: str = Form("Moderate"),
    sleep_duration: float = Form(...),
    stress_level: str = Form(...),
    family_history: str = Form("No"),
    polyuria: str = Form("No"),
    polydipsia: str = Form("No"),
    sudden_weight_loss: str = Form("No"),
    polyphagia: str = Form("No"),
    visual_blurring: str = Form("No"),
    db = Depends(get_db)
):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Session expired", status_code=303)
    data = DiabetesInput(
        age=age, gender=gender, height=height, weight=weight,
        physical_activity_level=physical_activity_level,
        diet_quality=diet_quality, sleep_duration=sleep_duration,
        stress_level=stress_level, family_history=family_history,
        polyuria=polyuria, polydipsia=polydipsia,
        sudden_weight_loss=sudden_weight_loss, polyphagia=polyphagia,
        visual_blurring=visual_blurring
    )
    try:
        result = await diabetes_predict(data)
        
        # Calculate BMI for display
        bmi = weight / ((height/100)**2)
        
        # Get AI Suggestions
        ai_report = get_dietary_suggestions("Diabetes", result["confidence_score"], data.dict())
        
        # Save to history
        user_email = request.state.user["sub"]
        
        risk_level = result["prediction_result"].split(' ')[0]
        new_record = {
            "user_email": user_email,
            "test_type": "Diabetes",
            "risk_score": result["confidence_score"],
            "risk_level": risk_level,
            "created_at": datetime.datetime.utcnow()
        }
        db["assessments"].insert_one(new_record)
        
        return templates.TemplateResponse("dashboard.html", {
            "request": request,
            "risk_score": result["confidence_score"],
            "risk_level": risk_level,
            "assessment_date": datetime.datetime.now(),
            "display_info": {"BMI": bmi},
            "inputs": data.dict(),
            "ai_report": ai_report
        })
    except Exception as e:
        print(f"Diabetes Processing Error: {e}")
        return templates.TemplateResponse("risk_test.html", {
            "request": request,
            "error": f"Clinical processing failed: {str(e)}. Please check your inputs and try again."
        })

# Lung Cancer Web Routes
@router.get("/lung-cancer")
async def lung_form(request: Request):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Authentication required", status_code=303)
    return templates.TemplateResponse("lung_cancer.html", {"request": request})

@router.post("/lung-cancer")
async def lung_process(
    request: Request,
    age: int = Form(...),
    gender: int = Form(...),
    smoking: int = Form(...),
    yellow_fingers: int = Form(...),
    anxiety: int = Form(...),
    peer_pressure: int = Form(...),
    chronic_disease: int = Form(...),
    fatigue: int = Form(...),
    allergy: int = Form(...),
    wheezing: int = Form(...),
    alcohol_consuming: int = Form(...),
    coughing: int = Form(...),
    shortness_of_breath: int = Form(...),
    swallowing_difficulty: int = Form(...),
    chest_pain: int = Form(...),
    db = Depends(get_db)
):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Session expired", status_code=303)
    data = LungInput(
        age=age, gender=gender, smoking=smoking, yellow_fingers=yellow_fingers,
        anxiety=anxiety, peer_pressure=peer_pressure, chronic_disease=chronic_disease,
        fatigue=fatigue, allergy=allergy, wheezing=wheezing,
        alcohol_consuming=alcohol_consuming, coughing=coughing,
        shortness_of_breath=shortness_of_breath,
        swallowing_difficulty=swallowing_difficulty, chest_pain=chest_pain
    )
    try:
        result = await lung_predict(data)
        
        # Get AI Suggestions
        ai_report = get_dietary_suggestions("Lung Disease", result["confidence_score"], data.dict())
        
        # Save to history
        user_email = request.state.user["sub"]
        
        risk_level = result["prediction_result"].split(' ')[0]
        new_record = {
            "user_email": user_email,
            "test_type": "Lung Cancer",
            "risk_score": result["confidence_score"],
            "risk_level": risk_level,
            "created_at": datetime.datetime.utcnow()
        }
        db["assessments"].insert_one(new_record)
        
        return templates.TemplateResponse("lung_cancer_dashboard.html", {
            "request": request,
            "risk_score": result["confidence_score"],
            "risk_level": risk_level,
            "now": datetime.datetime.now(),
            "inputs": data.dict(),
            "ai_report": ai_report
        })
    except Exception as e:
        print(f"Lung Processing Error: {e}")
        return templates.TemplateResponse("lung_cancer.html", {
            "request": request,
            "error": f"Pulmonary analysis failed: {str(e)}. Please verify your clinical markers."
        })

# Kidney Web Routes
@router.get("/ckd")
async def kidney_form(request: Request):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Authentication required", status_code=303)
    return templates.TemplateResponse("ckd.html", {"request": request})

@router.post("/ckd")
async def kidney_process(
    request: Request,
    Age: int = Form(...),
    BMI: float = Form(...),
    SystolicBP: int = Form(...),
    Gender: int = Form(...),
    SocioeconomicStatus: int = Form(...),
    EducationLevel: int = Form(...),
    Smoking: int = Form(...),
    AlcoholConsumption: float = Form(...),
    PhysicalActivity: float = Form(...),
    DietQuality: str = Form("Good"),
    FamilyHistoryKidneyDisease: int = Form(0),
    FamilyHistoryHypertension: int = Form(0),
    FamilyHistoryDiabetes: int = Form(0),
    PreviousAcuteKidneyInjury: int = Form(0),
    UrinaryTractInfections: int = Form(0),
    db = Depends(get_db)
):
    if not request.state.user:
        return RedirectResponse(url="/auth/login?error=Session expired", status_code=303)
    data = KidneyInput(
        Age=Age, BMI=BMI, SystolicBP=SystolicBP, Gender=Gender,
        SocioeconomicStatus=SocioeconomicStatus, EducationLevel=EducationLevel,
        Smoking=Smoking, AlcoholConsumption=AlcoholConsumption,
        PhysicalActivity=PhysicalActivity, DietQuality=DietQuality,
        FamilyHistoryKidneyDisease=FamilyHistoryKidneyDisease,
        FamilyHistoryHypertension=FamilyHistoryHypertension,
        FamilyHistoryDiabetes=FamilyHistoryDiabetes,
        PreviousAcuteKidneyInjury=PreviousAcuteKidneyInjury,
        UrinaryTractInfections=UrinaryTractInfections
    )
    try:
        result = await kidney_predict(data)
        
        # Get AI Suggestions
        ai_report = get_dietary_suggestions("Kidney Disease", result["confidence_score"], data.dict())
        
        # Save to history
        user_email = request.state.user["sub"]
        
        risk_level = result["prediction_result"].split(' ')[0]
        new_record = {
            "user_email": user_email,
            "test_type": "Kidney Disease",
            "risk_score": result["confidence_score"],
            "risk_level": risk_level,
            "created_at": datetime.datetime.utcnow()
        }
        db["assessments"].insert_one(new_record)
        
        return templates.TemplateResponse("ckd_dashboard.html", {
            "request": request,
            "risk_score": result["confidence_score"],
            "risk_level": risk_level,
            "now": datetime.datetime.now(),
            "inputs": data.dict(),
            "ai_report": ai_report
        })
    except Exception as e:
        print(f"Kidney Processing Error: {e}")
        return templates.TemplateResponse("ckd.html", {
            "request": request,
            "error": f"Renal assessment failed: {str(e)}. Please try again."
        })
