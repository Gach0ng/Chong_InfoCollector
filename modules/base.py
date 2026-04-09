"""
基础模块接口定义
所有信息收集模块都应该继承这个基类
"""
from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseModule(ABC):
    """信息收集模块的基类"""

    @property
    @abstractmethod
    def name(self) -> str:
        """模块名称，用于命令行参数识别"""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """模块功能描述"""
        pass

    @abstractmethod
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行信息收集

        Args:
            target: 目标（域名、IP等）
            **kwargs: 其他参数

        Returns:
            Dict[str, Any]: 统一格式的结果字典
            {
                'success': bool,  # 是否成功
                'module': str,    # 模块名称
                'target': str,    # 目标
                'data': Any,      # 收集到的数据
                'error': str      # 错误信息（如果有）
            }
        """
        pass

    def _create_result(self, target: str, success: bool = True,
                      data: Any = None, error: str = None) -> Dict[str, Any]:
        """创建标准格式的返回结果"""
        return {
            'success': success,
            'module': self.name,
            'target': target,
            'data': data,
            'error': error
        }
