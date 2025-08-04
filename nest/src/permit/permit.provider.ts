import { Permit } from 'permitio';

console.log('PERMIT_API_KEY:', process.env.PERMIT_API_KEY);
console.log('PDP_URL:', process.env.PDP_URL);

export const permit = new Permit({
  token: process.env.PERMIT_API_KEY!,
  pdp: process.env.PDP_URL!,
}); 