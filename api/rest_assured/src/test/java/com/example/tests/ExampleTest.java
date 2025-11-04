package com.example.tests;

import org.junit.jupiter.api.Test;
import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.equalTo;

public class ExampleTest {
    @Test
    void status200() {
        given()
            .baseUri(System.getenv().getOrDefault("API_BASE_URL", "https://httpbin.org"))
        .when()
            .get("/status/200")
        .then()
            .statusCode(200);
    }
}
