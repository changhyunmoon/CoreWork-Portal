plugins {
    id("corework.spring-service")
}

dependencies {
    implementation(libs.spring.boot.starter.data.jpa)
    implementation(libs.spring.boot.starter.flyway)
    implementation(libs.flyway.database.postgresql)
    runtimeOnly(libs.postgresql)
    // local 프로필에서만 jdbc:p6spy URL로 활성화된다.
    runtimeOnly(libs.p6spy)

    implementation(libs.querydsl.jpa)
    annotationProcessor(libs.querydsl.apt) { artifact { classifier = "jpa" } }
    annotationProcessor(libs.jakarta.persistence.api)
}
