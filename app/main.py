from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import pandas as pd
from typing import List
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

@app.post("/offer")
async def create_offer(offer: Offer):
    """Create a new offer with product details."""
    logger.info("Creating offer: %s", offer)
    offers.append(offer)
    return {"message": "Offer created", "offer": offer}

@app.post("/leads/upload")
async def upload_leads(file: UploadFile = File(...)):
    """Upload a CSV file containing leads."""
    logger.info("Uploading leads from %s", file.filename)
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV")
    leads.clear()
    try:
        leads.extend(parse_csv(await file.read()))
        logger.info("Uploaded %d leads", len(leads))
        return {"message": f"Uploaded {len(leads)} leads"}
    except Exception as e:
        logger.error("Error parsing CSV: %s", str(e))
        raise HTTPException(status_code=400, detail=f"Error parsing CSV: {str(e)}")

@app.post("/score")
async def score_leads_endpoint():
    """Score all uploaded leads based on the latest offer."""
    logger.info("Starting lead scoring")
    if not offers:
        logger.error("No offer available")
        raise HTTPException(status_code=400, detail="No offer available")
    if not leads:
        logger.error("No leads uploaded")
        raise HTTPException(status_code=400, detail="No leads uploaded")
    
    try:
        scored_leads.clear()
        scored_leads.extend(score_leads(leads, offers[-1]))
        logger.info("Scored %d leads", len(scored_leads))
        return {"message": f"Scored {len(scored_leads)} leads"}
    except Exception as e:
        logger.error("Scoring failed: %s", str(e))
        raise HTTPException(status_code=500, detail=f"Scoring failed: {str(e)}")

@app.get("/results", response_model=List[ScoredLead])
async def get_results():
    """Retrieve scored leads."""
    logger.info("Fetching %d scored leads", len(scored_leads))
    return scored_leads

@app.get("/results/export")
async def export_results():
    """Export scored leads as CSV."""
    logger.info("Exporting scored leads")
    if not scored_leads:
        logger.error("No scored leads available")
        raise HTTPException(status_code=400, detail="No scored leads available")
    csv_content = export_to_csv(scored_leads)
    return JSONResponse(content={"csv": csv_content})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)