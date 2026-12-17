// 모든 Java 모듈 공통: Java 25, 인코딩, Spring Boot BOM, Lombok, JSpecify, Spotless, JUnit Platform
plugins {
    java
    id("com.diffplug.spotless")
}

val libs = the<VersionCatalogsExtension>().named("libs")
fun lib(alias: String) = libs.findLibrary(alias).get()

group = "com.corework"
version = "0.0.1-SNAPSHOT"

java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(25)
    }
}

// Spring Boot BOM을 모든 의존성 구성에 적용해 버전을 한곳에서 관리한다.
val bom = dependencies.platform(lib("spring-boot-dependencies"))
listOf(
    "implementation",
    "compileOnly",
    "annotationProcessor",
    "testImplementation",
    "testCompileOnly",
    "testAnnotationProcessor",
).forEach { dependencies.add(it, bom) }

dependencies {
    "compileOnly"(lib("lombok"))
    "annotationProcessor"(lib("lombok"))
    "testCompileOnly"(lib("lombok"))
    "testAnnotationProcessor"(lib("lombok"))

    "implementation"(lib("jspecify"))

    "testImplementation"(lib("spring-boot-starter-test"))
    "testRuntimeOnly"("org.junit.platform:junit-platform-launcher")
}

tasks.withType<JavaCompile>().configureEach {
    options.encoding = "UTF-8"
    options.compilerArgs.add("-parameters")
}

tasks.withType<Test>().configureEach {
    useJUnitPlatform()
}

spotless {
    java {
        target("src/**/*.java")
        palantirJavaFormat(libs.findVersion("palantir-java-format").get().requiredVersion)
        removeUnusedImports()
        trimTrailingWhitespace()
        endWithNewline()
    }
}
