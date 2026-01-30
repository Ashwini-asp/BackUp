app.service("UserService", function($http) {

    var BASE_URL = "http://127.0.0.1:8000/user";

    this.getUsers = function() {
        return $http.get(BASE_URL);
    };

    this.createUser = function(user) {
        return $http.post(BASE_URL+"/", user);
    };

    this.updateUser = function(user) {
        return $http.put(BASE_URL + "/" + user.id, user);
    };

    this.deleteUser = function(id) {
        return $http.delete(BASE_URL + "/" + id);
    };

});
