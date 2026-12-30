from feto_spec import build_spec, to_csv


def test_arabic_spec_generates_odoo_payload_and_csv():
    notes = """
    - تتبع الشحنات لحظياً برقم الطلب
    - دعم لوحة تحكم عربية RTL
    """
    spec = build_spec("بوابة الشحنات", notes)
    assert spec["language"] == "ar"
    assert len(spec["tasks"]) == 2
    assert spec["odoo_jsonrpc"]["params"]["args"][3] == "project.task"
    assert "T-01" in to_csv(spec)
