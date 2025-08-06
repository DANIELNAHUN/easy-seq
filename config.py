import os
import seqlog as sl
import logging
from dotenv import load_dotenv
import datetime
import time
import inspect

load_dotenv()

class Seqlog:

    def __init__(self, appname=None):
        self.appname = appname if appname else "easy-seq"
        self.environment = os.getenv("SECLOG_ENVIRONMENT", "prod")
        self.adapter = None
        self._configure_logger()

    def _configure_logger(self):
        sl.log_to_seq(
            api_key=os.getenv("SECLOG_APIKEY"),
            server_url=os.getenv("SECLOG_URLSERVER"),
            level=logging.INFO,
            auto_flush_timeout=2,
            support_extra_properties=True,
            support_stack_info=True,
        )
        logger = logging.getLogger(self.appname)
        self.adapter = logging.LoggerAdapter(logger)


