var app = angular.module('userApp', ['ngSanitize']);
console.log('Angular app created');

app.controller('UserCtrl', function ($scope, $http) {

    var API_URL = "http://127.0.0.1:8000/user/";

    // Initialize user object
    $scope.user = {};

    // GET all users
    $scope.loadUsers = function () {
        $http.get(API_URL)
            .then(function (res) {
                $scope.users = res.data;
                console.log('Loaded users:', res.data);
            }, function (err) {
                console.error('Error loading users:', err);
                $scope.users = [];
            });
    };

    // POST or PUT
    $scope.saveUser = function () {
        if ($scope.user && $scope.user.id) {
            // PUT
            $http.put(API_URL + $scope.user.id + "/", $scope.user)
                .then(function () {
                    $scope.loadUsers();
                    $scope.user = {};
                }, function (err) {
                    console.error('Error updating user:', err);
                });
        } else {
            // POST
            $http.post(API_URL, $scope.user)
                .then(function () {
                    $scope.loadUsers();
                    $scope.user = {};
                }, function (err) {
                    console.error('Error creating user:', err);
                });
        }
    };

    // Edit
    $scope.editUser = function (user) {
        $scope.user = angular.copy(user);
        // Scroll to top smoothly when editing
        window.scrollTo({ top: 0, behavior: 'smooth' });
    };

    // DELETE
    $scope.deleteUser = function (id) {
        $http.delete(API_URL + id + "/")
            .then(function () {
                $scope.loadUsers();
            }, function (err) {
                console.error('Error deleting user:', err);
            });
    };

    // Clear form
    $scope.clearForm = function() {
        $scope.user = {};
    };

    // Initial load
    $scope.loadUsers();
});

app.controller('CustomerCtrl', function ($scope, $http) {
    var API_URL = "http://127.0.0.1:8000/customer/";

    $scope.loadCustomers = function () {
        $http.get(API_URL)
            .then(function (res) {
                $scope.customers = res.data;
                console.log('Loaded customers:', res.data);
            }, function (err) {
                console.error('Error loading customers:', err);
                $scope.customers = [];
            });
    };

    $scope.saveCustomer = function () {
        if ($scope.customer && $scope.customer.id) {
            $http.put(API_URL + $scope.customer.id + "/", $scope.customer)
                .then(function () {
                    $scope.loadCustomers();
                    $scope.customer = {};
                }, function (err) {
                    console.error('Error updating customer:', err);
                });
        } else {
            $http.post(API_URL, $scope.customer)
                .then(function () {
                    $scope.loadCustomers();
                    $scope.customer = {};
                }, function (err) {
                    console.error('Error creating customer:', err);
                });
        }
    };

    $scope.editCustomer = function (c) {
        $scope.customer = angular.copy(c);
    };

    $scope.deleteCustomer = function (id) {
        $http.delete(API_URL + id + "/")
            .then(function () {
                $scope.loadCustomers();
            }, function (err) {
                console.error('Error deleting customer:', err);
            });
    };

    $scope.loadCustomers();
});


app.controller('PlanCtrl', function ($scope, $http) {
    var API_URL = "http://127.0.0.1:8000/plan/";

    $scope.loadPlans = function () {
        $http.get(API_URL)
            .then(function (res) {
                $scope.plans = res.data;
                console.log('Loaded plans:', res.data);
            }, function (err) {
                console.error('Error loading plans:', err);
                $scope.plans = [];
            });
    };

    $scope.savePlan = function () {
        if ($scope.plan && $scope.plan.id) {
            $http.put(API_URL + $scope.plan.id + "/", $scope.plan)
                .then(function () {
                    $scope.loadPlans();
                    $scope.plan = {};
                }, function (err) {
                    console.error('Error updating plan:', err);
                });
        } else {
            $http.post(API_URL, $scope.plan)
                .then(function () {
                    $scope.loadPlans();
                    $scope.plan = {};
                }, function (err) {
                    console.error('Error creating plan:', err);
                });
        }
    };

    $scope.editPlan = function (p) {
        $scope.plan = angular.copy(p);
    };

    $scope.deletePlan = function (id) {
        $http.delete(API_URL + id + "/")
            .then(function () {
                $scope.loadPlans();
            }, function (err) {
                console.error('Error deleting plan:', err);
            });
    };

    $scope.clearForm = function() {
        $scope.plan = {};
    };

    $scope.loadPlans();
});

app.controller('RecipeCtrl', function ($scope, $http) {
    var API_URL = "http://127.0.0.1:8000/recipe/";

    // Category choices for dropdown
    $scope.category_choices = [
        { value: 'veg', label: 'Veg' },
        { value: 'non-veg', label: 'Non-Veg' },
        { value: 'vegan', label: 'Vegan' }
    ];

    $scope.loadRecipes = function () {
        $http.get(API_URL)
            .then(function (res) {
                $scope.recipes = res.data;
                console.log('Loaded recipes:', res.data);
            }, function (err) {
                console.error('Error loading recipes:', err);
                $scope.recipes = [];
            });
    };

    $scope.saveRecipe = function () {
        if ($scope.recipe && $scope.recipe.id) {
            $http.put(API_URL + $scope.recipe.id + "/", $scope.recipe)
                .then(function () {
                    $scope.loadRecipes();
                    $scope.recipe = {};
                }, function (err) {
                    console.error('Error updating recipe:', err);
                });
        } else {
            $http.post(API_URL, $scope.recipe)
                .then(function () {
                    $scope.loadRecipes();
                    $scope.recipe = {};
                }, function (err) {
                    console.error('Error creating recipe:', err);
                });
        }
    };

    $scope.editRecipe = function (r) {
        $scope.recipe = angular.copy(r);
    };

    $scope.deleteRecipe = function (id) {
        $http.delete(API_URL + id + "/")
            .then(function () {
                $scope.loadRecipes();
            }, function (err) {
                console.error('Error deleting recipe:', err);
            });
    };

    $scope.clearForm = function() {
        $scope.recipe = {};
    };

    $scope.loadRecipes();
});

app.controller('LoginCtrl', function ($scope, $http) {
    var API_URL = "http://127.0.0.1:8000/user/login/";

    $scope.credentials = {};
    $scope.loginError = null;

    $scope.login = function () {
        $scope.loginError = null;
        $http.post(API_URL, $scope.credentials)
            .then(function (res) {
                // Store auth token and user info
                localStorage.setItem('authToken', res.data.token || 'logged-in');
                localStorage.setItem('currentUser', JSON.stringify({ 
                    email: res.data.email,
                    name: res.data.name 
                }));
                
                // on successful login redirect to chat.html (AI Boat chat interface)
                window.location.href = "chat.html";
            }, function (err) {
                console.error('Login error:', err);
                if (err && err.data && err.data.error) {
                    $scope.loginError = err.data.error;
                } else {
                    $scope.loginError = 'Login failed. Check credentials.';
                }
            });
    };
});

// Chat Controller - Recipe AI Boat Chat Interface
app.controller('ChatCtrl', function ($scope, $http, $timeout, $sce) {
    var CHAT_API_URL = "http://127.0.0.1:8000/chat/";
    
    $scope.messages = [];
    $scope.chatSessions = [];
    $scope.currentSessionId = null;
    $scope.newMessage = '';
    $scope.isTyping = false;
    $scope.currentUser = {};
    
    // Initialize
    $scope.initChat = function() {
        // Get current user
        try {
            $scope.currentUser = JSON.parse(localStorage.getItem('currentUser') || '{}');
        } catch (e) {}
        
        // Load chat sessions
        $scope.loadSessions();
    };
    
    // Load all chat sessions
    $scope.loadSessions = function() {
        $http.get(CHAT_API_URL)
            .then(function(res) {
                $scope.chatSessions = res.data;
                console.log('Loaded chat sessions:', res.data);
            }, function(err) {
                console.error('Error loading sessions:', err);
            });
    };
    
    // Start a new chat
    $scope.newChat = function() {
        $scope.messages = [];
        $scope.currentSessionId = null;
        $scope.newMessage = '';
        $timeout(function() {
            $scope.scrollToBottom();
        });
    };
    
    // Select a session
    $scope.selectSession = function(session) {
        $scope.currentSessionId = session.session_id;
        $scope.messages = session.messages || [];
        $timeout(function() {
            $scope.scrollToBottom();
        });
    };
    
    // Delete a session
    $scope.deleteSession = function(sessionId, event) {
        event.stopPropagation();
        if (confirm('Are you sure you want to delete this conversation?')) {
            $http.delete(CHAT_API_URL + sessionId + '/')
                .then(function() {
                    $scope.loadSessions();
                    if ($scope.currentSessionId === sessionId) {
                        $scope.newChat();
                    }
                }, function(err) {
                    console.error('Error deleting session:', err);
                });
        }
    };
    
    // Send a message
    $scope.sendMessage = function() {
        if (!$scope.newMessage.trim() || $scope.isTyping) return;
        
        var message = $scope.newMessage.trim();
        $scope.newMessage = '';
        
        // Add user message immediately
        $scope.messages.push({
            role: 'user',
            content: message,
            created_at: new Date().toISOString()
        });
        
        $scope.isTyping = true;
        $timeout(function() {
            $scope.scrollToBottom();
        });
        
        // Send to API
        var payload = {
            message: message,
            session_id: $scope.currentSessionId,
            new_session: !$scope.currentSessionId
        };
        
        $http.post(CHAT_API_URL, payload)
            .then(function(res) {
                $scope.isTyping = false;
                
                // Update session ID if new session
                if (res.data.session_id) {
                    $scope.currentSessionId = res.data.session_id;
                }
                
                // Add AI response
                if (res.data.ai_message) {
                    $scope.messages.push({
                        role: 'assistant',
                        content: res.data.ai_message.content,
                        created_at: res.data.ai_message.created_at
                    });
                }
                
                // Reload sessions to update list
                $scope.loadSessions();
                
                $timeout(function() {
                    $scope.scrollToBottom();
                });
            }, function(err) {
                $scope.isTyping = false;
                console.error('Error sending message:', err);
                
                // Add error message
                $scope.messages.push({
                    role: 'assistant',
                    content: "I'm sorry, I encountered an error. Please try again.",
                    created_at: new Date().toISOString()
                });
                
                $timeout(function() {
                    $scope.scrollToBottom();
                });
            });
    };
    
    // Send suggestion
    $scope.sendSuggestion = function(message) {
        $scope.newMessage = message;
        $scope.sendMessage();
    };
    
    // Handle keydown
    $scope.handleKeydown = function(event) {
        if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            $scope.sendMessage();
        }
    };
    
    // Get user initial
    $scope.getUserInitial = function() {
        if ($scope.currentUser && $scope.currentUser.email) {
            return $scope.currentUser.email.charAt(0).toUpperCase();
        }
        return 'U';
    };
    
    // Format message content (simple markdown-like formatting)
    $scope.formatMessage = function(content) {
        if (!content) return '';
        
        // Escape HTML first - use < and > to properly escape angle brackets
        var formatted = content
            .replace(/&/g, '&amp;')
            .replace(/</g, '<')
            .replace(/>/g, '>');
        
        // Format bold text
        formatted = formatted.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        
        // Format headers (lines starting with #)
        formatted = formatted.replace(/^### (.*$)/gim, '<h4 style="margin: 1rem 0 0.5rem; color: var(--ocean-deep);">$1</h4>');
        formatted = formatted.replace(/^## (.*$)/gim, '<h3 style="margin: 1rem 0 0.5rem; color: var(--ocean-deep);">$1</h3>');
        
        // Format recipe blocks
        formatted = formatted.replace(/🍗/g, '<span style="font-size: 1.2em;">🍗</span>');
        formatted = formatted.replace(/🍝/g, '<span style="font-size: 1.2em;">🍝</span>');
        formatted = formatted.replace(/🥗/g, '<span style="font-size: 1.2em;">🥗</span>');
        formatted = formatted.replace(/🍽️/g, '<span style="font-size: 1.2em;">🍽️</span>');
        formatted = formatted.replace(/👨‍🍳/g, '<span style="font-size: 1.2em;">👨‍🍳</span>');
        formatted = formatted.replace(/🥦/g, '<span style="font-size: 1.2em;">🥦</span>');
        
        // Format list items
        formatted = formatted.replace(/^- (.*$)/gim, '<li style="margin-left: 1.5rem; margin-bottom: 0.25rem;">$1</li>');
        formatted = formatted.replace(/^\* (.*$)/gim, '<li style="margin-left: 1.5rem; margin-bottom: 0.25rem;">$1</li>');
        
        // Format numbered lists
        formatted = formatted.replace(/^\d+\. (.*$)/gim, '<li style="margin-left: 1.5rem; margin-bottom: 0.25rem; list-style: decimal;">$1</li>');
        
        // Convert newlines to paragraphs
        var paragraphs = formatted.split(/\n\n+/);
        formatted = paragraphs.map(function(p) {
            p = p.trim();
            if (!p) return '';
            // If it doesn't start with a tag, wrap in paragraph
            if (!p.match(/^<(h[3-6]|ul|ol|li|div|span|p)/)) {
                // Check if it contains list items
                if (p.indexOf('<li') !== -1) {
                    // Wrap list items in ul
                    p = p.replace(/(<li.*<\/li>)+/g, function(match) {
                        return '<ul style="margin: 0.5rem 0; padding-left: 1.5rem;">' + match + '</ul>';
                    });
                    return '<div style="margin: 0.5rem 0;">' + p + '</div>';
                }
                return '<p style="margin: 0.5rem 0;">' + p + '</p>';
            }
            return p;
        }).join('');
        
        // Clean up empty paragraphs
        formatted = formatted.replace(/<p style="margin: 0\.5rem 0;"><\/p>/g, '');
        formatted = formatted.replace(/<p style="margin: 0\.5rem 0;">\s*<\/p>/g, '');
        
        // Trust the HTML content
        return $sce.trustAsHtml(formatted);
    };
    
    // Scroll to bottom
    $scope.scrollToBottom = function() {
        $timeout(function() {
            var container = document.getElementById('chatMessages');
            if (container) {
                container.scrollTop = container.scrollHeight;
            }
        }, 50);
    };
    
    // Initial load
    $scope.initChat();
});

// Custom directive for auto-expanding textarea
app.directive('autoExpand', function($timeout) {
    return {
        restrict: 'A',
        link: function(scope, element) {
            element.on('input', function() {
                var scrollPos = element.scrollTop;
                element.css('height', 'auto');
                element.css('height', (element[0].scrollHeight) + 'px');
                element.scrollTop(scrollPos);
            });
            
            // Initial height
            $timeout(function() {
                element.css('height', 'auto');
                element.css('height', (element[0].scrollHeight) + 'px');
            });
        }
    };
});

// Custom directive for scroll to bottom
app.directive('scrollBottom', function($timeout) {
    return {
        restrict: 'A',
        link: function(scope, element) {
            scope.$watch(function() {
                return element.children().length;
            }, function() {
                $timeout(function() {
                    element[0].scrollTop = element[0].scrollHeight;
                });
            });
        }
    };
});

