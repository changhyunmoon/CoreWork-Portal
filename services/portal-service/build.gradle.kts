plugins {
    id("corework.spring-service")
}

dependencies {
    implementation(libs.spring.boot.starter.thymeleaf)
    implementation(libs.spring.boot.starter.restclient)
}
