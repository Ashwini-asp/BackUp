import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Plan {
  id?: number;
  name: string;
  duration: number;
  price: number;
}

@Injectable({
  providedIn: 'root'
})
export class PlanService {
  private apiUrl = '/api/plans';

  constructor(private http: HttpClient) {}

  /**
   * Fetches the list of all plans from the API.
   */
  getPlans(): Observable<Plan[]> {
    return this.http.get<Plan[]>(this.apiUrl);
  }

  /**
   * Fetches a single plan by ID from the API.
   */
  getPlan(id: number): Observable<Plan> {
    return this.http.get<Plan>(`${this.apiUrl}/${id}`);
  }

  /**
   * Sends a POST request to create a new plan record.
   */
  addPlan(plan: Plan): Observable<Plan> {
    return this.http.post<Plan>(this.apiUrl, plan);
  }

  /**
   * Sends a PUT request to update an existing plan record.
   */
  updatePlan(id: number, plan: Plan): Observable<Plan> {
    return this.http.put<Plan>(`${this.apiUrl}/${id}`, plan);
  }

  /**
   * Sends a DELETE request to remove a plan record.
   */
  deletePlan(id: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}/${id}`);
  }
}

