import { NextRequest, NextResponse } from 'next/server';
import { Permit } from 'permitio';

const permit = new Permit({
  token: process.env.PERMIT_API_KEY!,
  pdp: process.env.PDP_URL!,
});

export async function middleware(req: NextRequest) {
  // Only run for /api/protected/* routes
  if (!req.nextUrl.pathname.startsWith('/api/protected/')) {
    return NextResponse.next();
  }

  const user = req.headers.get('user');
  const action = "create"
  const resource = "Post"

  console.log(user, action, resource);
  if (!user) {
    return new NextResponse(JSON.stringify({ message: 'missing the required headers' }), { status: 403 });
  }

  try {
    const permitted = await permit.check(user, action, resource);
    if (!permitted) {
      return new NextResponse(JSON.stringify({ message: 'You are not authorized to access this resource' }), { status: 403 });
    }
    return NextResponse.next();
  } catch (err) {
    return new NextResponse(JSON.stringify({ error: 'Permission check failed' }), { status: 500 });
  }
}

export const config = {
  matcher: ['/api/protected/:path*'],
};