import gradio as gr
from datetime import datetime

def ascension_execute(release_manifest, feature_flags=None, request_id=None):
    return {
        "rite_id": f"asc-{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "status": "completed",
        "current_phase": "Vigilance & Transmutation",
        "synthesis": {"message": "Release successfully promoted to production."},
        "request_id": request_id or "N/A"
    }

def ascension_validate(release_manifest):
    valid = bool(release_manifest and release_manifest.get("version"))
    return {
        "valid": valid,
        "errors": [] if valid else [{"code": "INVALID_MANIFEST", "message": "Missing version field"}]
    }

def initiation_execute(employee_data, role, start_date=None, required_accesses=None):
    return {
        "rite_id": f"init-{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "status": "completed",
        "current_phase": "Compliance Sealing & Activation",
        "compliance_sealed": True,
        "access_ledger": required_accesses or []
    }

def initiation_validate(employee_data, role):
    errors = []
    if not employee_data.get("email"):
        errors.append({"code": "MISSING_EMAIL", "message": "Email is required"})
    if not role:
        errors.append({"code": "MISSING_ROLE", "message": "Role is required"})
    return {"valid": len(errors) == 0, "errors": errors}

with gr.Blocks(title="Rites v1.5 - MCP Playground", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🛠️ Rites v1.5 — MCP Server Playground")
    gr.Markdown("Interactive testing environment for the Master Sacred Rite System")

    with gr.Tabs():
        with gr.TabItem("Rite of Ascension v1.5"):
            with gr.Row():
                with gr.Column():
                    manifest = gr.JSON(label="Release Manifest", value={"version": "2.4.1"})
                    flags = gr.JSON(label="Feature Flags", value={})
                    req_id = gr.Textbox(label="Request ID")
                    gr.Button("Execute Rite").click(ascension_execute, [manifest, flags, req_id], gr.JSON())
                with gr.Column():
                    gr.JSON(label="Result")

        with gr.TabItem("Rite of Initiation v1.5"):
            with gr.Row():
                with gr.Column():
                    emp_data = gr.JSON(label="Employee Data", value={"full_name": "Alex Rivera", "email": "alex@company.com"})
                    role = gr.Textbox(label="Role", value="Senior Systems Engineer")
                    gr.Button("Execute Onboarding").click(initiation_execute, [emp_data, role], gr.JSON())

if __name__ == "__main__":
    demo.launch()