# Spring Boot 项目模板规范 (Spring Boot Project Template)

## 🏗️ 项目层级结构

典型的 Maven 项目布局：

- `src/main/java/com/yourcompany/`
  - `controller/`: REST 接口层。使用 `@RestController`。
  - `service/`: 业务逻辑接口。使用 `@Service`。
  - `mapper/`: MyBatis / MyBatis Plus 数据映射接口。使用 `@Mapper`。
  - `pojo/`
    - `entity/`: 对应数据库表结构的实体类。使用 Lombok `@Data` 配合 MyBatis Plus `@TableName`。
    - `param/`: 对应请求参数 DTO。
    - `vo/`: 对应返回结果 VO。
  - `common/`: 包含异常处理、配置和常量。

## 📋 模块规范

### Result 封装

```java
@Data
public class Result<T> {
    private int code;
    private String message;
    private T data;

    public static <T> Result<T> success(T data) {
        // 实现返回成功数据的静态方法
    }
}
```

### MyBatis Plus 基本实体

```java
@Data
@TableName("your_table_name")
public class BaseEntity {
    @TableId(type = IdType.AUTO)
    private Long id;
    private LocalDateTime createTime;
    private LocalDateTime updateTime;
}
```

### 控制器风格

- RESTful 风格命名。
- 业务处理必须逻辑上归于 `Service` 接口，控制器仅处理参数传递。
- 使用 Swagger/Knife4j `@Tag` 和 `@Operation` 标注。
