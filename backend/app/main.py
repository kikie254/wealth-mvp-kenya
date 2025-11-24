from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from . import services

def create_app():
    app = FastAPI(title="Wealth MVP Kenya - Backend (Minimal)")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.post('/api/v1/import/payslip')
    def import_payslip(payload: dict):
        fmt = payload.get("format")
        content = payload.get("content","")
        if fmt == "csv":
            parsed = services.payslip_parser.parse_payslip_csv(content)
            return {"parsed": parsed}
        else:
            raise HTTPException(status_code=400, detail="Unsupported format")

    @app.post('/api/v1/simulate')
    def simulate(payload: dict):
        scenario = payload.get("scenario")
        params = payload.get("params", {})
        try:
            result = services.simulation_engine.run_simulation(scenario, params)
            return {"scenario": scenario, "result": result}
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))

    @app.get('/api/v1/recommendations')
    def recommendations():
        recs = [
            { "action":"Avoid 18% car loan; consider saving & T-bills", "impact":1200000, "confidence":85, "timeline":"5 years" },
            { "action":"Delay apartment purchase; invest in T-bills at 13%", "impact":2000000, "confidence":75, "timeline":"10 years" }
        ]
        return recs

    @app.get('/api/v1/metrics')
    def metrics():
        return {"debt_to_income": 0.42, "savings_rate": 0.12, "net_worth_projection": 2500000}

    return app

app = create_app()
