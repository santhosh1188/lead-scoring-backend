from typing import List
from .models import Lead, Offer, ScoredLead
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def score_leads(leads: List[Lead], offer: Offer) -> List[ScoredLead]:
    """Score leads based on rule-based and AI-based logic."""
    scored_leads = []
    
    for lead in leads:
        rule_score = 0
        
        if "director" in lead.role.lower() or "head" in lead.role.lower() or "vp" in lead.role.lower():
            rule_score += 20  
        elif "manager" in lead.role.lower() or "specialist" in lead.role.lower():
            rule_score += 10
        
        
        if any(icp in lead.industry.lower() for icp in offer.ideal_use_cases):
            rule_score += 20  
        elif "saas" in lead.industry.lower() or "tech" in lead.industry.lower():
            rule_score += 10  
        
        if all([lead.name, lead.role, lead.company, lead.industry, lead.location, lead.linkedin_bio]):
            rule_score += 10
        
        logger.info("Mocking AI response for %s", lead.name)
        if "head" in lead.role.lower() and "saas" in lead.industry.lower():
            ai_response = {
                "intent": "High",
                "reasoning": "Head of Growth role in SaaS industry perfectly matches the B2B SaaS mid-market use case."
            }
        elif "manager" in lead.role.lower() or "specialist" in lead.role.lower() or "saas" in lead.industry.lower() or "tech" in lead.industry.lower():
            ai_response = {
                "intent": "Medium",
                "reasoning": "Role or industry shows moderate fit for the offer."
            }
        else:
            ai_response = {
                "intent": "Low",
                "reasoning": "Role (e.g., intern) or industry (e.g., retail) is not relevant to the offer."
            }
        
        ai_points = {"High": 50, "Medium": 30, "Low": 10}[ai_response["intent"]]
        
        final_score = rule_score + ai_points
        scored_lead = ScoredLead(
            name=lead.name,
            role=lead.role,
            company=lead.company,
            intent=ai_response["intent"],
            score=final_score,
            reasoning=ai_response["reasoning"]
        )
        scored_leads.append(scored_lead)
    
    return scored_leads