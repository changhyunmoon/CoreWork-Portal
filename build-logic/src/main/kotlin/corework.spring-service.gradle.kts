// services/* : 독립 실행 Spring Boot 애플리케이션
plugins {
    id("corework.java-conventions")
    id("org.springframework.boot")
}

val libs = the<VersionCatalogsExtension>().named("libs")
fun lib(alias: String) = libs.findLibrary(alias).get()

dependencies {
    "implementation"(lib("spring-boot-starter-webmvc"))
    "implementation"(lib("spring-boot-starter-validation"))
    "implementation"(lib("spring-boot-starter-actuator"))
    // Micrometer Tracing (OpenTelemetry 브리지): traceId 생성·전파, 로그 상관관계
    "implementation"(lib("spring-boot-starter-opentelemetry"))
}
