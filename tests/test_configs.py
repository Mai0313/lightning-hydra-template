import hydra
from lightning import Trainer, LightningModule, LightningDataModule
from omegaconf import DictConfig
from hydra.core.hydra_config import HydraConfig


def test_train_config(cfg_train: DictConfig) -> None:
    """Instantiate data, model, and trainer from the training config."""
    assert cfg_train
    assert cfg_train.data
    assert cfg_train.model
    assert cfg_train.trainer

    HydraConfig().set_config(cfg_train)

    assert isinstance(hydra.utils.instantiate(cfg_train.data), LightningDataModule)
    assert isinstance(hydra.utils.instantiate(cfg_train.model), LightningModule)
    assert isinstance(hydra.utils.instantiate(cfg_train.trainer), Trainer)


def test_eval_config(cfg_eval: DictConfig) -> None:
    """Instantiate data, model, and trainer from the evaluation config."""
    assert cfg_eval
    assert cfg_eval.data
    assert cfg_eval.model
    assert cfg_eval.trainer

    HydraConfig().set_config(cfg_eval)

    assert isinstance(hydra.utils.instantiate(cfg_eval.data), LightningDataModule)
    assert isinstance(hydra.utils.instantiate(cfg_eval.model), LightningModule)
    assert isinstance(hydra.utils.instantiate(cfg_eval.trainer), Trainer)
