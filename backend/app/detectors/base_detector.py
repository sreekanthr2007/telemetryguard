from abc import ABC, abstractmethod
from typing import List, Tuple, Dict, Any
from app.schemas.common_event import TelemetryEvent
from app.schemas.alert_schema import DetectorResult

class BaseDetector(ABC):
    """
    Abstract Base Class for all 7 Threat Detector Modules.
    Every detector implements detect(event, entity_state) -> DetectorResult
    """
    
    @property
    @abstractmethod
    def detector_name(self) -> str:
        """Returns unique detector string identifier"""
        pass

    @abstractmethod
    def detect(self, event: TelemetryEvent, entity_state: Dict[str, Any]) -> DetectorResult:
        """
        Evaluates an incoming event against rolling entity state.
        Returns DetectorResult containing score (0-100), list of reasons, and evidence metadata.
        """
        pass


class DetectorRegistry:
    """Dynamic Plugin Registry for Threat Detectors"""
    _registry: Dict[str, BaseDetector] = {}

    @classmethod
    def register(cls, detector_instance: BaseDetector):
        cls._registry[detector_instance.detector_name] = detector_instance
        print(f"[Registry] Registered threat detector: {detector_instance.detector_name}")

    @classmethod
    def get_all(cls) -> List[BaseDetector]:
        return list(cls._registry.values())
