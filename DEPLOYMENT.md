# Deployment Guide

This backend is built with FastAPI. You have chosen to deploy on **Vercel** alongside the Frontend.

## 1. Prerequisites
- A Vercel Account.
- Access to your **Supabase** and **Razorpay** dashboards.

## 2. Environment Variables
Set the following environment variables in your Vercel Project Settings:

| Variable | Description |
|----------|-------------|
| `SUPABASE_URL` | Your Supabase Project URL |
| `SUPABASE_SERVICE_KEY` | **Service Role Secret** |
| `RAZORPAY_KEY_ID` | **Live** Key ID |
| `RAZORPAY_KEY_SECRET` | **Live** Secret |
| `FRONTEND_URL` | Your Vercel Domain (e.g. `https://my-app.vercel.app`) |

## 3. Configuration
A `vercel.json` file has been created in the root directory to route requests:
- Frontend requests go to Next.js.
- Backend requests pointed at `/api/py/*` are routed to `backend/main.py`.

## 4. How to Deploy
1.  Push your code to GitHub.
2.  Import the repository in Vercel.
3.  Vercel should automatically detect the Next.js frontend.
4.  Add the Environment Variables.
5.  Deploy!

## 5. Important: API URL Update
Since we are using Vercel Rewrites, you might need to update your Frontend's `NEXT_PUBLIC_API_URL`.

**If deploying both on the same Vercel project:**
Set `NEXT_PUBLIC_API_URL` to `/api/py` (relative path).

**If deploying separately:**
Keep the full URL of the backend deployment.
