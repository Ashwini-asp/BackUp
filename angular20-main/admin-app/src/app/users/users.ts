import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService, User } from '../auth.service';

@Component({
  selector: 'app-users',
  imports: [CommonModule, FormsModule],
  templateUrl: './users.html',
  styleUrl: './users.css',
})
export class Users implements OnInit {
  users: User[] = [];
  isLoading: boolean = false;
  errorMessage: string = '';
  showAddForm: boolean = false;

  // New user form data
  newUser: User = {
    name: '',
    username: '',
    email: '',
    password: '',
    phone: ''
  };

  constructor(
    private authService: AuthService,
    private router: Router
  ) {}

  ngOnInit(): void {
    // Check if user is logged in
    if (!this.authService.isLoggedIn()) {
      this.router.navigate(['/login']);
      return;
    }
    this.loadUsers();
  }

  /**
   * Loads the list of users from the backend.
   */
  loadUsers(): void {
    this.isLoading = true;
    this.errorMessage = '';

    this.authService.getUsers().subscribe({
      next: (users) => {
        this.users = users;
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = 'Failed to load users. Please try again.';
        this.isLoading = false;
        console.error('Error loading users:', error);
      }
    });
  }

  /**
   * Toggles the add user form visibility.
   */
  toggleAddForm(): void {
    this.showAddForm = !this.showAddForm;
    if (!this.showAddForm) {
      this.resetNewUserForm();
    }
  }

  /**
   * Resets the new user form to empty values.
   */
  resetNewUserForm(): void {
    this.newUser = {
      name: '',
      username: '',
      email: '',
      password: '',
      phone: ''
    };
  }

  /**
   * Adds a new user to the database.
   */
  addUser(): void {
    if (!this.validateNewUser()) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.authService.addUser(this.newUser).subscribe({
      next: (user) => {
        this.users.push(user);
        this.isLoading = false;
        this.toggleAddForm();
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to add user. Please try again.';
        this.isLoading = false;
        console.error('Error adding user:', error);
      }
    });
  }

  /**
   * Validates the new user form data.
   */
  validateNewUser(): boolean {
    if (!this.newUser.name || !this.newUser.email || !this.newUser.password) {
      this.errorMessage = 'Please fill in all required fields (name, email, password)';
      return false;
    }
    return true;
  }

  /**
   * Logs out the current user.
   */
  logout(): void {
    this.authService.logout();
    this.router.navigate(['/login']);
  }
}
