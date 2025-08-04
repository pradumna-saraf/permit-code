import { CanActivate, ExecutionContext, Injectable, HttpException, HttpStatus } from '@nestjs/common';
import { permit } from './permit.provider';

@Injectable()
export class PermitGuard implements CanActivate {
  async canActivate(context: ExecutionContext): Promise<boolean> {
    const request = context.switchToHttp().getRequest();
    const user = request.body.user || request.headers['x-user'];
    const action = 'create';
    const resource = 'Post';
    if (!user) {
      throw new HttpException('Missing user info', HttpStatus.BAD_REQUEST);
    }
    try {
      const permitted = await permit.check(user, action, resource);
      return permitted;
    } catch (err) {
      throw new HttpException('Permission check failed', HttpStatus.INTERNAL_SERVER_ERROR);
    }
  }
} 