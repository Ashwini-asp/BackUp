import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../auth.service';
import { Customer, CustomerService } from '../customer.service';

@Component({
  selector: 'app-customers',
  imports: [CommonModule, FormsModule],
  templateUrl: './customers.html',
  styleUrl: './customers.css',
})
export class Customers implements OnInit {
  customers: Customer[] = [];
  isLoading: boolean = false;
  errorMessage: string = '';
  showAddForm: boolean = false;
  showEditForm: boolean = false;
  editingId: number | null = null;

  // New customer form data
  newCustomer: Customer = {
    name: '',
    email: '',
    phone: '',
    address: ''
  };

  // Edit customer form data
  editCustomer: Customer = {
    name: '',
    email: '',
    phone: '',
    address: ''
  };

  constructor(
    private authService: AuthService,
    private customerService: CustomerService,
    private router: Router
  ) {}

  ngOnInit(): void {
    if (!this.authService.isLoggedIn()) {
      this.router.navigate(['/login']);
      return;
    }
    this.loadCustomers();
  }

  /**
   * Loads the list of customers from the backend.
   */
  loadCustomers(): void {
    this.isLoading = true;
    this.errorMessage = '';

    this.customerService.getCustomers().subscribe({
      next: (customers) => {
        this.customers = customers;
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = 'Failed to load customers. Please try again.';
        this.isLoading = false;
        console.error('Error loading customers:', error);
      }
    });
  }

  /**
   * Toggles the add customer form visibility.
   */
  toggleAddForm(): void {
    this.showAddForm = !this.showAddForm;
    if (!this.showAddForm) {
      this.resetNewCustomerForm();
    }
  }

  /**
   * Resets the new customer form to empty values.
   */
  resetNewCustomerForm(): void {
    this.newCustomer = {
      name: '',
      email: '',
      phone: '',
      address: ''
    };
  }

  /**
   * Adds a new customer to the database.
   */
  addCustomer(): void {
    if (!this.validateNewCustomer()) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.customerService.addCustomer(this.newCustomer).subscribe({
      next: (customer) => {
        this.customers.push(customer);
        this.isLoading = false;
        this.toggleAddForm();
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to add customer. Please try again.';
        this.isLoading = false;
        console.error('Error adding customer:', error);
      }
    });
  }

  /**
   * Opens the edit form for a customer.
   */
  editCustomerById(customer: Customer): void {
    if (customer.id) {
      this.editingId = customer.id;
      this.editCustomer = {
        name: customer.name,
        email: customer.email,
        phone: customer.phone,
        address: customer.address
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
    this.editCustomer = {
      name: '',
      email: '',
      phone: '',
      address: ''
    };
  }

  /**
   * Updates an existing customer.
   */
  updateCustomer(): void {
    if (!this.editingId) {
      return;
    }

    if (!this.validateEditCustomer()) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.customerService.updateCustomer(this.editingId, this.editCustomer).subscribe({
      next: (customer) => {
        const index = this.customers.findIndex(c => c.id === this.editingId);
        if (index !== -1) {
          this.customers[index] = customer;
        }
        this.isLoading = false;
        this.cancelEdit();
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to update customer. Please try again.';
        this.isLoading = false;
        console.error('Error updating customer:', error);
      }
    });
  }

  /**
   * Deletes a customer from the database.
   */
  deleteCustomer(id: number): void {
    if (!confirm('Are you sure you want to delete this customer?')) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    this.customerService.deleteCustomer(id).subscribe({
      next: () => {
        this.customers = this.customers.filter(c => c.id !== id);
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = error.error?.error || 'Failed to delete customer. Please try again.';
        this.isLoading = false;
        console.error('Error deleting customer:', error);
      }
    });
  }

  /**
   * Validates the new customer form data.
   */
  validateNewCustomer(): boolean {
    if (!this.newCustomer.name || !this.newCustomer.email) {
      this.errorMessage = 'Please fill in all required fields (name, email)';
      return false;
    }
    return true;
  }

  /**
   * Validates the edit customer form data.
   */
  validateEditCustomer(): boolean {
    if (!this.editCustomer.name || !this.editCustomer.email) {
      this.errorMessage = 'Please fill in all required fields (name, email)';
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

