from fastapi import APIRouter
import httpx

router = APIRouter()

BASE_URL = "http://localhost:3001"

@router.get("/api/verification-jobs")
async def get_verification_jobs():
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/verificationJobLists"
        )
    return response.json()

@router.get("/api/verification-job-items")
async def get_verification_job_items():
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/verificationJobItems"
        )
    items = response.json()
    for item in items:
        item["lowestConfidence"] = min(
            item["affectedArea"]["confidence"],
            item["affectedLoss"]["confidence"],
            item["dateOfHarvest"]["confidence"]
        )
    return items

@router.get("/api/verification-job-items/{job_id}")
async def get_verification_job_items_by_job_id(job_id: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/verificationJobItems?jobId={job_id}"
        )
    items = response.json()
    for item in items:
        item["lowestConfidence"] = min(
            item["affectedArea"]["confidence"],
            item["affectedLoss"]["confidence"],
            item["dateOfHarvest"]["confidence"]
        )
    return items

@router.get("/api/verification-jobs/{job_id}")
async def get_verification_job_by_id(job_id: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/verificationJobLists?jobId={job_id}"
        )
    jobs = response.json()
    return jobs[0] if jobs else {"error": "Job not found"}