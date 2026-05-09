from django.shortcuts import render

# issues/views.py

import json
from django.http import JsonResponse
from rest_framework.decorators import api_view
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue

ISSUES_FILE    = "issues.json"
REPORTERS_FILE = "reporters.json"


# ── helpers ──────────────────────────────────────────

def read_json(filepath):
    with open(filepath, "r") as f:
        content = f.read()
        return json.loads(content) if content.strip() else []

def write_json(filepath, data):
    with open(filepath, "w") as f:
        f.write(json.dumps(data, indent=2))


# ── Reporter endpoints ────────────────────────────────

@api_view(["GET", "POST"])
def reporters(request):

    if request.method == "POST":
        data = request.data
        try:
            reporter = Reporter(
                id    = data["id"],
                name  = data["name"],
                email = data["email"],
                team  = data["team"]
            )
            reporter.validate()
        except (KeyError, ValueError) as e:
            return JsonResponse({"error": str(e)}, status=400)

        all_reporters = read_json(REPORTERS_FILE)
        all_reporters.append(reporter.to_dict())
        write_json(REPORTERS_FILE, all_reporters)

        return JsonResponse(reporter.to_dict(), status=201)

    if request.method == "GET":
        all_reporters = read_json(REPORTERS_FILE)

        # GET /api/reporters/?id=1
        reporter_id = request.GET.get("id")
        if reporter_id:
            for r in all_reporters:
                if r["id"] == int(reporter_id):
                    return JsonResponse(r, status=200)
            return JsonResponse({"error": "Reporter not found"}, status=404)

        # GET /api/reporters/
        return JsonResponse(all_reporters, safe=False, status=200)


# ── Issue endpoints ───────────────────────────────────

@api_view(["GET", "POST"])
def issues(request):

    if request.method == "POST":
        data = request.data
        try:
            priority = data["priority"]

            # ✅ pick correct subclass based on priority
            if priority == "critical":
                issue = CriticalIssue(
                    id          = data["id"],
                    title       = data["title"],
                    description = data["description"],
                    status      = data["status"],
                    priority    = priority,
                    reporter_id = data["reporter_id"]
                )
            elif priority == "low":
                issue = LowPriorityIssue(
                    id          = data["id"],
                    title       = data["title"],
                    description = data["description"],
                    status      = data["status"],
                    priority    = priority,
                    reporter_id = data["reporter_id"]
                )
            else:
                issue = Issue(
                    id          = data["id"],
                    title       = data["title"],
                    description = data["description"],
                    status      = data["status"],
                    priority    = priority,
                    reporter_id = data["reporter_id"]
                )

            issue.validate()

        except (KeyError, ValueError) as e:
            return JsonResponse({"error": str(e)}, status=400)

        all_issues = read_json(ISSUES_FILE)
        response_data = issue.to_dict()
        response_data["message"] = issue.describe()      # ✅ describe()

        all_issues.append(issue.to_dict())
        write_json(ISSUES_FILE, all_issues)

        return JsonResponse(response_data, status=201)

    if request.method == "GET":
        all_issues = read_json(ISSUES_FILE)

        # GET /api/issues/?id=1
        issue_id = request.GET.get("id")
        if issue_id:
            for issue in all_issues:
                if issue["id"] == int(issue_id):
                    return JsonResponse(issue, status=200)
            return JsonResponse({"error": "Issue not found"}, status=404)

        # GET /api/issues/?status=open
        status_filter = request.GET.get("status")
        if status_filter:
            filtered = [i for i in all_issues if i["status"] == status_filter]
            return JsonResponse(filtered, safe=False, status=200)

        # GET /api/issues/
        return JsonResponse(all_issues, safe=False, status=200)