app.controller("UserController", function($scope, UserService) {

    $scope.users = [];
    $scope.user = {};

    // Load users
    function loadUsers() {
        UserService.getUsers()
            .then(function(response) {
                $scope.users = response.data;
            })
            .catch(function(err) {
                console.error("Error loading users", err);
            });
    }

    loadUsers();

    // Create or Update user
    $scope.saveUser = function() {
        if ($scope.user.id) {
            UserService.updateUser($scope.user)
                .then(function() {
                    loadUsers();
                    $scope.reset();
                });
        } else {
            UserService.createUser($scope.user)
                .then(function() {
                    loadUsers();
                    $scope.reset();
                });
        }
    };

    // Edit user
    $scope.editUser = function(user) {
        $scope.user = angular.copy(user);
        $scope.user.password = ""; // never prefill password
    };

    // Delete user
    $scope.deleteUser = function(id) {
        if (confirm("Are you sure you want to delete this user?")) {
            UserService.deleteUser(id)
                .then(function() {
                    loadUsers();
                });
        }
    };

    // Reset form
    $scope.reset = function() {
        $scope.user = {};
    };

});
