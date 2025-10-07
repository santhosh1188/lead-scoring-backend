from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import List
import pandas as pd
import logging


from app.models import Offer, Lead, ScoredLead
from app.scoring import score_leads
from app.utils import parse_csv, export_to_csv

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Lead Scoring Backend")

offers = []
leads = []
scored_leads = []

@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {"message": "Lead Scoring Backend is running", "endpoints": ["/offer", "/leads/upload", "/score", "/results", "/results/export"]}

@app.post("/offer")
async def create_offer(offer: Offer):
    logger.info(f"Creating offer: {offer}")
    offers.append(offer)
    return {"message": "Offer created", "offer": offer}

@app.post("/leads/upload")
async def upload_leads(file: UploadFile = File(...)):
    logger.info(f"Uploading leads from {file.filename}")
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV")
    leads.clear()
    try:
        leads.extend(parse_csv(await file.read()))
        logger.info(f"Uploaded {len(leads)} leads")
        return {"message": f"Uploaded {len(leads)} leads"}
    except Exception as e:
        logger.error(f"CSV parse error: {e}")
        raise HTTPException(status_code=400, detail=f"Error parsing CSV: {str(e)}")

@app.post("/score")
async def score_leads_endpoint():
    logger.info("Starting lead scoring")
    if not offers:
        raise HTTPException(status_code=400, detail="No offer available")
    if not leads:
        raise HTTPException(status_code=400, detail="No leads uploaded")
    try:
        scored_leads.clear()
        scored_leads.extend(score_leads(leads, offers[-1]))
        logger.info(f"Scored {len(scored_leads)} leads")
        return {"message": f"Scored {len(scored_leads)} leads"}
    except Exception as e:
        logger.error(f"Scoring failed: {e}")
        raise HTTPException(status_code=500, detail=f"Scoring failed: {str(e)}")

@app.get("/results", response_model=List[ScoredLead])
async def get_results():
    logger.info(f"Fetching {len(scored_leads)} scored leads")
    if not scored_leads:
        logger.warning("No scored leads available")
        return []
    return scored_leads

@app.get("/results/export")
async def export_results():
    logger.info("Exporting scored leads")
    if not scored_leads:
        raise HTTPException(status_code=400, detail="No scored leads available")
    csv_content = export_to_csv(scored_leads)
    return JSONResponse(content={"csv": csv_content})