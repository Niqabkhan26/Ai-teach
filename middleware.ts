import { NextRequest, NextResponse } from "next/server";
import { locales } from "@/lib/i18n";

export function middleware(request: NextRequest) {
  const pathname = request.nextUrl.pathname;
  const hasLocale = locales.some(
    (locale) => pathname === `/${locale}` || pathname.startsWith(`/${locale}/`)
  );

  if (hasLocale || pathname.startsWith("/api/")) {
    return NextResponse.next();
  }

  const preferred = request.cookies.get("NEXT_LOCALE")?.value;
  const locale = locales.includes(preferred as (typeof locales)[number])
    ? preferred
    : "en";
  return NextResponse.redirect(new URL(`/${locale}${pathname}`, request.url));
}

export const config = {
  matcher: ["/((?!_next|favicon.ico|robots.txt|sitemap.xml|.*\\..*).*)"]
};
