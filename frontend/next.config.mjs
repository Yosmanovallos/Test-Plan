/** @type {import('next').NextConfig} */
const nextConfig = {
  // Required for the multi-stage Docker build (Stage 3 uses .next/standalone)
  output: "standalone",

  async rewrites() {
    // BACKEND_URL is a server-side env var used to proxy /api/* calls.
    // In Docker it points to the backend service; locally it falls back to localhost.
    const backendUrl =
      process.env.BACKEND_URL ?? "http://localhost:8000";
    return [
      {
        source: "/api/:path*",
        destination: `${backendUrl}/api/:path*`,
      },
    ];
  },
};

export default nextConfig;
