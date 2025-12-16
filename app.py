"""
Flask backend implementation for SCI (Supplier Collaboration Index) dashboard mock API.
Provides mock endpoints for dashboard metrics, supplier data, and collaboration metrics.
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime, timedelta
import random
import json

app = Flask(__name__)
CORS(app)

# Mock data for suppliers
SUPPLIERS = [
    {
        "id": 1,
        "name": "Acme Manufacturing",
        "code": "ACM001",
        "industry": "Manufacturing",
        "region": "North America",
        "status": "Active",
        "rating": 4.5,
        "collaboration_score": 85
    },
    {
        "id": 2,
        "name": "Global Tech Supplies",
        "code": "GTS002",
        "industry": "Technology",
        "region": "Europe",
        "status": "Active",
        "rating": 4.2,
        "collaboration_score": 78
    },
    {
        "id": 3,
        "name": "Eastern Materials Ltd",
        "code": "EML003",
        "industry": "Materials",
        "region": "Asia Pacific",
        "status": "Active",
        "rating": 4.8,
        "collaboration_score": 92
    },
    {
        "id": 4,
        "name": "Precision Components Co",
        "code": "PCC004",
        "industry": "Electronics",
        "region": "North America",
        "status": "Inactive",
        "rating": 3.9,
        "collaboration_score": 65
    },
    {
        "id": 5,
        "name": "Quality Logistics Group",
        "code": "QLG005",
        "industry": "Logistics",
        "region": "Europe",
        "status": "Active",
        "rating": 4.6,
        "collaboration_score": 88
    }
]

# Mock data for collaboration metrics
COLLABORATION_METRICS = {
    "communication_frequency": random.randint(70, 95),
    "response_time_hours": random.randint(2, 24),
    "issue_resolution_rate": random.randint(80, 99),
    "on_time_delivery_rate": random.randint(85, 99),
    "quality_score": random.randint(80, 99),
    "compliance_rating": random.randint(85, 100)
}

# Mock data for performance trends
def generate_performance_trend(days=30):
    """Generate mock performance trend data for the specified number of days."""
    trend = []
    base_date = datetime.utcnow() - timedelta(days=days)
    
    for i in range(days):
        current_date = base_date + timedelta(days=i)
        trend.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "score": random.randint(70, 95),
            "deliveries": random.randint(5, 50),
            "issues": random.randint(0, 5)
        })
    
    return trend


@app.route("/api/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "SCI Dashboard API"
    }), 200


@app.route("/api/dashboard/summary", methods=["GET"])
def get_dashboard_summary():
    """Get overall dashboard summary metrics."""
    return jsonify({
        "total_suppliers": len(SUPPLIERS),
        "active_suppliers": sum(1 for s in SUPPLIERS if s["status"] == "Active"),
        "average_collaboration_score": round(sum(s["collaboration_score"] for s in SUPPLIERS) / len(SUPPLIERS), 1),
        "average_rating": round(sum(s["rating"] for s in SUPPLIERS) / len(SUPPLIERS), 2),
        "last_updated": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/suppliers", methods=["GET"])
def get_suppliers():
    """Get all suppliers with optional filtering."""
    status_filter = request.args.get("status")
    region_filter = request.args.get("region")
    
    suppliers = SUPPLIERS.copy()
    
    if status_filter:
        suppliers = [s for s in suppliers if s["status"] == status_filter]
    
    if region_filter:
        suppliers = [s for s in suppliers if s["region"] == region_filter]
    
    return jsonify({
        "count": len(suppliers),
        "suppliers": suppliers,
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/suppliers/<int:supplier_id>", methods=["GET"])
def get_supplier(supplier_id):
    """Get details for a specific supplier."""
    supplier = next((s for s in SUPPLIERS if s["id"] == supplier_id), None)
    
    if not supplier:
        return jsonify({"error": "Supplier not found"}), 404
    
    # Return supplier with additional details
    return jsonify({
        **supplier,
        "metrics": COLLABORATION_METRICS,
        "performance_trend": generate_performance_trend(30),
        "last_interaction": (datetime.utcnow() - timedelta(hours=random.randint(1, 72))).isoformat(),
        "contracts": random.randint(1, 10),
        "total_orders": random.randint(50, 500)
    }), 200


@app.route("/api/metrics/collaboration", methods=["GET"])
def get_collaboration_metrics():
    """Get overall collaboration metrics."""
    supplier_id = request.args.get("supplier_id")
    
    if supplier_id:
        supplier = next((s for s in SUPPLIERS if s["id"] == int(supplier_id)), None)
        if not supplier:
            return jsonify({"error": "Supplier not found"}), 404
        supplier_name = supplier["name"]
    else:
        supplier_name = "All Suppliers"
    
    return jsonify({
        "supplier": supplier_name,
        "metrics": COLLABORATION_METRICS,
        "benchmark": {
            "communication_frequency": 80,
            "response_time_hours": 12,
            "issue_resolution_rate": 95,
            "on_time_delivery_rate": 95,
            "quality_score": 90,
            "compliance_rating": 95
        },
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/metrics/performance", methods=["GET"])
def get_performance_metrics():
    """Get performance metrics with trend data."""
    supplier_id = request.args.get("supplier_id")
    days = int(request.args.get("days", 30))
    
    if supplier_id:
        supplier = next((s for s in SUPPLIERS if s["id"] == int(supplier_id)), None)
        if not supplier:
            return jsonify({"error": "Supplier not found"}), 404
        supplier_name = supplier["name"]
    else:
        supplier_name = "All Suppliers"
    
    return jsonify({
        "supplier": supplier_name,
        "period_days": days,
        "trend": generate_performance_trend(days),
        "summary": {
            "average_score": round(sum(random.randint(70, 95) for _ in range(days)) / days, 1),
            "total_deliveries": random.randint(100, 500),
            "total_issues": random.randint(5, 50),
            "improvement_trend": random.choice(["up", "down", "stable"])
        },
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/alerts", methods=["GET"])
def get_alerts():
    """Get active alerts and issues."""
    severity = request.args.get("severity")  # critical, warning, info
    
    all_alerts = [
        {
            "id": 1,
            "supplier_id": 4,
            "supplier_name": "Precision Components Co",
            "severity": "critical",
            "message": "Delivery delays observed - 3 out of 5 recent orders missed deadline",
            "created_at": (datetime.utcnow() - timedelta(hours=2)).isoformat()
        },
        {
            "id": 2,
            "supplier_id": 2,
            "supplier_name": "Global Tech Supplies",
            "severity": "warning",
            "message": "Quality score dropped below threshold - investigate immediately",
            "created_at": (datetime.utcnow() - timedelta(hours=6)).isoformat()
        },
        {
            "id": 3,
            "supplier_id": 1,
            "supplier_name": "Acme Manufacturing",
            "severity": "info",
            "message": "Upcoming contract review scheduled for next week",
            "created_at": (datetime.utcnow() - timedelta(hours=24)).isoformat()
        },
        {
            "id": 4,
            "supplier_id": 3,
            "supplier_name": "Eastern Materials Ltd",
            "severity": "info",
            "message": "Performance improvement - 98% on-time delivery this month",
            "created_at": (datetime.utcnow() - timedelta(hours=48)).isoformat()
        }
    ]
    
    if severity:
        all_alerts = [a for a in all_alerts if a["severity"] == severity]
    
    return jsonify({
        "count": len(all_alerts),
        "alerts": all_alerts,
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/reports/comparison", methods=["GET"])
def get_comparison_report():
    """Generate a comparison report between suppliers."""
    supplier_ids = request.args.getlist("suppliers")
    
    if not supplier_ids:
        return jsonify({"error": "At least one supplier ID is required"}), 400
    
    comparison_suppliers = [
        s for s in SUPPLIERS 
        if str(s["id"]) in supplier_ids
    ]
    
    if not comparison_suppliers:
        return jsonify({"error": "No matching suppliers found"}), 404
    
    return jsonify({
        "comparison": {
            "suppliers": comparison_suppliers,
            "metrics": {
                "average_rating": round(sum(s["rating"] for s in comparison_suppliers) / len(comparison_suppliers), 2),
                "average_collaboration_score": round(sum(s["collaboration_score"] for s in comparison_suppliers) / len(comparison_suppliers), 1),
                "active_count": sum(1 for s in comparison_suppliers if s["status"] == "Active")
            }
        },
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/reports/export", methods=["POST"])
def export_report():
    """Export report in specified format."""
    data = request.get_json()
    report_type = data.get("type", "pdf")  # pdf, excel, csv
    supplier_id = data.get("supplier_id")
    
    if supplier_id:
        supplier = next((s for s in SUPPLIERS if s["id"] == supplier_id), None)
        if not supplier:
            return jsonify({"error": "Supplier not found"}), 404
    
    return jsonify({
        "export": {
            "format": report_type,
            "filename": f"sci_report_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.{report_type}",
            "size_bytes": random.randint(10000, 500000),
            "ready": True,
            "download_url": f"/api/reports/download/{random.randint(1000, 9999)}"
        },
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/settings", methods=["GET"])
def get_settings():
    """Get dashboard settings and configurations."""
    return jsonify({
        "settings": {
            "theme": "light",
            "language": "en",
            "timezone": "UTC",
            "notifications_enabled": True,
            "auto_refresh_interval": 300,
            "default_view": "summary",
            "rows_per_page": 10
        },
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/settings", methods=["PUT"])
def update_settings():
    """Update dashboard settings."""
    data = request.get_json()
    
    return jsonify({
        "settings": data,
        "message": "Settings updated successfully",
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
