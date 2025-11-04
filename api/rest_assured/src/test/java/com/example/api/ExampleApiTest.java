package com.example.api;

import io.restassured.RestAssured;
import org.junit.jupiter.api.Test;

import static org.hamcrest.Matchers.equalTo;

public class ExampleApiTest {
    @Test
    void getPost() {
        RestAssured
            .given()
            .baseUri("https://jsonplaceholder.typicode.com")
            .when()
            .get("/posts/1")
            .then()
            .statusCode(200)
            .body("id", equalTo(1));
    }
}


