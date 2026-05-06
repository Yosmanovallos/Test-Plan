/** @type {import('next').NextConfig} */
const nextConfig = {
  // Required for the multi-stage Docker build (Stage 3 uses .next/standalone)
  output: "standalone",

  // Prevent Next.js from stripping trailing slashes before middleware runs.
  // FastAPI returns 307 redirects for paths missing trailing slashes, and those
  // redirects carry absolute http://backend:8000/... URLs the browser can't resolve.
  // With this flag, middleware receives the original URL (trailing slash intact)
  // and proxies it correctly.
  skipTrailingSlashRedirect: true,
};

export default nextConfig;
