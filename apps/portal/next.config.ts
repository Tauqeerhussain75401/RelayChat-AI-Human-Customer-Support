import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // The portal talks to the FastAPI backend; set NEXT_PUBLIC_API_URL in .env.local.
  reactStrictMode: true,
};

export default nextConfig;
