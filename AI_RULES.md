# AI Rules

1. 所有新数据结构必须更新：
   - spec/
   - docs/
   - tests/

2. Adapter 必须：
   - 返回 UnifiedSample
   - 不允许返回 dict

3. Dataset 输出必须稳定（字段不可变）

4. 不允许修改 golden tests

5. 新数据源必须：
   - 提供 adapter
   - 提供 example + test

## 命名规范（必须遵守）

1. 类名：
   - 使用 PascalCase
   - 必须是名词
   - 示例：UnifiedSample, BaseAdapter

2. 函数 / 方法：
   - 使用 snake_case
   - 必须是动词开头
   - 示例：load_data, build_dataset

3. 属性：
   - 使用 snake_case
   - 必须是名词
   - 示例：video_path, question_text

4. 布尔变量：
   - 必须使用 is_/has_/should_ 前缀

5. 文件名：
   - 使用 snake_case
   - 文件名必须表达职责

6. Adapter 类：
   - 必须命名为 XxxAdapter

7. Dataset 类：
   - 必须命名为 XxxDataset

8. 不允许：
   - 使用拼音
   - 使用缩写（除非通用，如 id, url）