import { Routes } from '@angular/router';
import { Login } from './login/login';
import { Users } from './users/users';
import { Customers } from './customers/customers';
import { Plans } from './plans/plans';
import { authGuard } from './auth.guard';

export const routes: Routes = [
  { path: 'login', component: Login },
  { 
    path: 'users', 
    component: Users,
    canActivate: [authGuard]
  },
  { 
    path: 'customers', 
    component: Customers,
    canActivate: [authGuard]
  },
  { 
    path: 'plans', 
    component: Plans,
    canActivate: [authGuard]
  },
  { 
    path: '', 
    redirectTo: '/customers', 
    pathMatch: 'full' 
  }
];

