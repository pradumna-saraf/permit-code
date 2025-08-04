import { Controller, Post, Body, HttpException, HttpStatus, UseGuards, Get, Req } from '@nestjs/common';
import { permit } from './permit/permit.provider';
import { PermitGuard } from './permit/permit.guard';

@Controller()
export class AppController {
  @Get()
  getHello() {
    return { message: 'Hello, NestJS with Permit!' };
  }

  @Post('register')
  async register(@Body() body: { email: string, first_name: string, last_name: string }) {
    const { email, first_name, last_name } = body;
    if (!email || !first_name || !last_name) {
      throw new HttpException('Missing required fields', HttpStatus.BAD_REQUEST);
    }
    try {
      const user = await permit.api.users.sync({
        key: email,
        email,
        first_name,
        last_name,
      });
      const assignedRole = {
        user: email,
        role: 'Reader',
        tenant: 'default',
      };
      const response = await permit.api.users.assignRole(assignedRole);
      return {
        message: 'User registered and role assigned',
        user,
        role_assignment: response,
      };
    } catch (err) {
      throw new HttpException('Failed to sync user', HttpStatus.INTERNAL_SERVER_ERROR);
    }
  }

  @UseGuards(PermitGuard)
  @Post('posts')
  async posts(@Body() body: { user: string }) {
    // The guard already checks permission for action 'create' on resource 'Post'
    return { message: 'User is permitted' };
  }
}
