
from base_plugin import BasePlugin, HookResult

__id__ = "ghost_messages"
__name__ = "Ghost Messages"
__description__ = "История удалённых сообщений"
__author__ = "Ghost Messages"
__version__ = "0.1.0"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.6.3"
__category__ = ["chats", "privacy"]


class GhostMessagesPlugin(BasePlugin):

    def on_plugin_load(self):
        self.add_hook("TL_updateNewMessage")
        self.add_hook("TL_updateNewChannelMessage")
        self.add_hook("TL_updateDeleteMessages")
        self.add_hook("TL_updateDeleteChannelMessages")

        self.logger.info("Ghost Messages loaded")

    def on_update_hook(self, update_name, account, update):
        self.logger.info(
            f"Ghost Messages event: {update_name}"
        )

        return HookResult()
        
