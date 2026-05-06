import { NextRequest, NextResponse } from "next/server";

export function middleware(request: NextRequest) {
  const backendUrl = process.env.BACKEND_URL ?? "http://localhost:8000";
  const { pathname, search } = request.nextUrl;
  // Preserves the full pathname including trailing slash and the query string.
  // NextResponse.rewrite() proxies server-side so the browser never sees
  // http://backend:8000 URLs.
  const target = `${backendUrl}${pathname}${search}`;
  return NextResponse.rewrite(target);
}

export const config = {
  matcher: "/api/:path*",
};
