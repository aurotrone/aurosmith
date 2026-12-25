#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time    : 2023/8/30
@Author  : mashenquan
@File    : test_aurosmith_llm.py
"""
from aurosmith.provider.aurosmith_api import AurosmithLLM
from tests.aurosmith.provider.mock_llm_config import mock_llm_config


def test_aurosmith():
    llm = AurosmithLLM(mock_llm_config)
    assert llm


if __name__ == "__main__":
    test_aurosmith()
