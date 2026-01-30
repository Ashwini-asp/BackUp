import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../auth.service';
import { Plan, PlanService } from '../plan.service';

@Component({
  selector: 'app-plans',
  imports: [CommonModule, FormsModule],
  templateUrl: './plans.html',
  styleUrl: './plans.css',
})
export class Plans implements OnInit {
  plans: Plan[] = [];
  isLoading: boolean = false;
  errorMessage: string = '';
  showAddForm: boolean = false;
  showEditForm: boolean = false;
  editingId: number | null = null;

  // New plan form data
  newPlan: Plan = {
    name: '',
    duration: 0,
    price: 0
  };

  // Edit plan form data
  editPlan: Plan = {
    name: '',
    duration: 0,
    price: 0
  };

  constructor(
    private authService: AuthService,
    private planService: PlanService,
    private router: Router
  ) {}

  ngOnInit(): void {
    if (!this.authService.isLoggedIn()) {
      this.router.navigate(['/login']);
      return;
    }
    this.loadPlans();
  }

  /**
   * Loads the list of plans from the backend.
   */
  loadPlans(): void {
    this.isLoading = true;
    this.errorMessage = '';

    this.planService.getPlans().subscribe({
      next: (plans) => {
        this.plans = plans;
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = 'Failed to load plans. Please try again.';
        this.isLoading = false;
        console.error('Error loading plans:', error);
      }
    });
  }

  /**
   * Toggles the add plan form visibility.
   */
  toggleAddForm(): void {
    this.showAddForm = !this.showAddForm;
    if (!this.showAddForm) {
      this.resetNewPlanForm();
    }
  }

  /**
   * Resets the new plan form to empty values.
   */
  resetNewPlanForm(): void {
    this.newPlan = {
      name: '',
      duration: 0,
      price: 0
    };
  }

  /**
   * Adds a new plan to the database.
   */
  addPlan(): void {
    if (!this.validateNewPlan()) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.planService.addPlan(this.newPlan).subscribe({
      next: (plan) => {
        this.plans.push(plan);
        this.isLoading = false;
        this.toggleAddForm();
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to add plan. Please try again.';
        this.isLoading = false;
        console.error('Error adding plan:', error);
      }
    });
  }

  /**
   * Opens the edit form for a plan.
   */
  editPlanById(plan: Plan): void {
    if (plan.id) {
      this.editingId = plan.id;
      this.editPlan = {
        name: plan.name,
        duration: plan.duration,
        price: plan.price
      };
      this.showEditForm = true;
    }
  }

  /**
   * Cancels the edit mode.
   */
  cancelEdit(): void {
    this.showEditForm = false;
    this.editingId = null;
    this.editPlan = {
      name: '',
      duration: 0,
      price: 0
    };
  }

  /**
   * Updates an existing plan.
   */
  updatePlan(): void {
    if (!this.editingId) {
      return;
    }

    if (!this.validateEditPlan()) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.planService.updatePlan(this.editingId, this.editPlan).subscribe({
      next: (plan) => {
        const index = this.plans.findIndex(p => p.id === this.editingId);
        if (index !== -1) {
          this.plans[index] = plan;
        }
        this.isLoading = false;
        this.cancelEdit();
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to update plan. Please try again.';
        this.isLoading = false;
        console.error('Error updating plan:', error);
      }
    });
  }

  /**
   * Deletes a plan from the database.
   */
  deletePlan(id: number): void {
    if (!confirm('Are you sure you want to delete this plan?')) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.planService.deletePlan(id).subscribe({
      next: () => {
        this.plans = this.plans.filter(p => p.id !== id);
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to delete plan. Please try again.';
        this.isLoading = false;
        console.error('Error deleting plan:', error);
      }
    });
  }

  /**
   * Validates the new plan form data.
   */
  validateNewPlan(): boolean {
    if (!this.newPlan.name) {
      this.errorMessage = 'Please fill in the plan name';
      return false;
    }
    if (this.newPlan.duration < 0) {
      this.errorMessage = 'Duration must be a positive number';
      return false;
    }
    if (this.newPlan.price < 0) {
      this.errorMessage = 'Price must be a positive number';
      return false;
    }
    return true;
  }

  /**
   * Validates the edit plan form data.
   */
  validateEditPlan(): boolean {
    if (!this.editPlan.name) {
      this.errorMessage = 'Please fill in the plan name';
      return false;
    }
    if (this.editPlan.duration < 0) {
      this.errorMessage = 'Duration must be a positive number';
      return false;
    }
    if (this.editPlan.price < 0) {
      this.errorMessage = 'Price must be a positive number';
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

