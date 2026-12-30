from data_pipeline import run_pipeline
def test_run_pipeline():
    assert run_pipeline([1,None,2])==[1,2]
from data_pipeline.pipeline import job_margin
def test_margin():
    assert job_margin(1000,400,4)["profit"]==300
    assert job_margin(500,400,4)["flag"]=="UNDERPRICED"
