import json

class DingTalkConfig:
    def __init__(self, secret, token):
        self.secret = secret
        self.token = token

class LlmConfig:
    def __init__(self):
        pass

class MonitorConfig:
    def __init__(self):
        pass

class TelegramConfig:
    def __init__(self):
        pass

class TraderConfig:
    def __init__(self, default_trade_amount_usd, enabled, gas_price_multiplier, high_confidence_amount_usd, max_price_change_1h, max_trade_amount_usd, medium_confidence_amount_usd, min_confidence, min_liquidity_usd, min_volume_usd, private_keys, router_addresses, rpc_urls, slippage_tolerance):
        self.default_trade_amount_usd = default_trade_amount_usd
        self.enabled = enabled
        self.gas_price_multiplier = gas_price_multiplier
        self.high_confidence_amount_usd = high_confidence_amount_usd
        self.max_price_change_1h = max_price_change_1h
        self.max_trade_amount_usd = max_trade_amount_usd
        self.medium_confidence_amount_usd = medium_confidence_amount_usd
        self.min_confidence = min_confidence
        self.min_liquidity_usd = min_liquidity_usd
        self.min_volume_usd = min_volume_usd
        self.private_keys = private_keys
        self.router_addresses = router_addresses
        self.rpc_urls = rpc_urls
        self.slippage_tolerance = slippage_tolerance
        self.__post_init__()

    def __post_init__(self):
        if self.private_keys is None:
            self.private_keys = {}
        if self.router_addresses is None:
            self.router_addresses = {}
        if self.rpc_urls is None:
            self.rpc_urls = {}

class Config:
    def __init__(self, monitor=None, llm=None, trader=None, telegram=None, dingtalk=None):
        self.monitor = monitor if monitor else MonitorConfig()
        self.llm = llm if llm else LlmConfig()
        self.trader = trader if trader else TraderConfig()
        self.telegram = telegram if telegram else TelegramConfig()
        self.dingtalk = dingtalk if dingtalk else DingTalkConfig()

cfg = None

def load_config():
    global cfg
    with open('config.json', 'r') as f:
        config_data = json.load(f)
        cfg = Config(
            monitor=config_data.get('monitor'),
            llm=config_data.get('llm'),
            trader=config_data.get('trader'),
            telegram=config_data.get('telegram'),
            dingtalk=config_data.get('dingtalk')
        )
    return cfg