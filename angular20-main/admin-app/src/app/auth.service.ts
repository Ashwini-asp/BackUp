import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface User {
  id?: number;
  name: string;
  username: string;
  email: string;
  password: string;
  phone: string;
}

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private apiUrl = '/api';
  private userKey = 'currentUser';

  constructor(private http: HttpClient) {}

  /**
   * Helper to check if running in browser
   */
  private isBrowser(): boolean {
    return typeof window !== 'undefined' && typeof localStorage !== 'undefined';
  }

  /**
   * Sends a POST request to the Django login endpoint
   * and stores the user in localStorage upon success.
   */
  login(email: string, password: string): Observable<User> {
    return this.http.post<User>(`${this.apiUrl}/users/login/`, { email, password });
  }

  /**
   * Fetches the list of all users from the API.
   */
  getUsers(): Observable<User[]> {
    return this.http.get<User[]>(`${this.apiUrl}/users/`);
  }

  /**
   * Sends a POST request to create a new user record.
   */
  addUser(user: User): Observable<User> {
    return this.http.post<User>(`${this.apiUrl}/users/`, user);
  }

  /**
   * Checks if a user is currently stored in local storage.
   */
  isLoggedIn(): boolean {
    if (!this.isBrowser()) {
      return false;
    }
    const user = localStorage.getItem(this.userKey);
    return user !== null;
  }

  /**
   * Gets the current user from local storage.
   */
  getCurrentUser(): User | null {
    if (!this.isBrowser()) {
      return null;
    }
    const userStr = localStorage.getItem(this.userKey);
    return userStr ? JSON.parse(userStr) : null;
  }

  /**
   * Stores the user in local storage.
   */
  setUser(user: User): void {
    if (this.isBrowser()) {
      localStorage.setItem(this.userKey, JSON.stringify(user));
    }
  }

  /**
   * Removes the user from local storage (logout).
   */
  logout(): void {
    if (this.isBrowser()) {
      localStorage.removeItem(this.userKey);
    }
  }
}

