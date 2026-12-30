from data_pipeline import run_pipeline
def test_run_pipeline():
    assert run_pipeline([1,None,2])==[1,2]
