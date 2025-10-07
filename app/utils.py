import pandas as pd
from io import StringIO
from typing import List
from .models import Lead, ScoredLead  # Added ScoredLead import

def parse_csv(content: bytes) -> List[Lead]:
    """Parse CSV content into a list of Lead objects."""
    df = pd.read_csv(StringIO(content.decode('utf-8')))
    required_columns = ['name', 'role', 'company', 'industry', 'location', 'linkedin_bio']
    if not all(col in df.columns for col in required_columns):
        raise ValueError("CSV missing required columns")
    
    leads = []
    for _, row in df.iterrows():
        leads.append(Lead(**{col: str(row[col]) for col in required_columns}))
    return leads

def export_to_csv(scored_leads: List[ScoredLead]) -> str:
    """Export scored leads to CSV string."""
    data = [lead.dict() for lead in scored_leads]
    df = pd.DataFrame(data)
    return df.to_csv(index=False)