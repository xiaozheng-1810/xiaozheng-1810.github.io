# Python 测试与工程实践

测试检查行为而非实现细节。单元测试适合计算和路由逻辑，接口测试覆盖输入、状态码、数据范围及失败处理。

```python
import unittest

def double(number: int) -> int:
    return number * 2

class DoubleTests(unittest.TestCase):
    def test_double_negative(self):
        self.assertEqual(double(-2), -4)

if __name__ == "__main__":
    unittest.main()
```

保存为 test_demo.py，执行 python -m unittest test_demo。知识库示例提供 unittest 和 FastAPI TestClient 测试；数据库或模型服务可在测试环境中使用隔离数据或受控替身。

环境变量承载配置，不要提交密钥；依赖应记录版本范围，更新后重新运行测试。练习：为检索增加空问题和文档过长测试。
