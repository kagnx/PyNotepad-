#!/usr/bin/env python3
"""
PyNotepad++ Plugin Desteği
"""

import os
import sys
import importlib.util
from pathlib import Path
from typing import Dict, List, Any, Callable


class PluginManager:
    """Plugin yönetim sistemi"""

    def __init__(self, app_dir=None):
        self._plugins: Dict[str, Any] = {}
        self._hooks: Dict[str, List[Callable]] = {
            "on_file_open": [],
            "on_file_save": [],
            "on_text_changed": [],
            "on_theme_change": [],
            "on_language_change": [],
            "on_editor_created": [],
            "on_menu_setup": [],
        }
        self._app_dir = app_dir or os.path.dirname(os.path.abspath(__file__))
        self._plugins_dir = os.path.join(self._app_dir, "plugins")

    def discover_plugins(self) -> List[str]:
        """Mevcut pluginleri keşfet"""
        discovered = []

        if not os.path.exists(self._plugins_dir):
            os.makedirs(self._plugins_dir, exist_ok=True)
            return discovered

        for item in os.listdir(self._plugins_dir):
            plugin_path = os.path.join(self._plugins_dir, item)
            if os.path.isdir(plugin_path):
                # Plugin dizini
                init_file = os.path.join(plugin_path, "__init__.py")
                if os.path.exists(init_file):
                    discovered.append(item)
            elif item.endswith(".py") and not item.startswith("_"):
                # Tek dosyalık plugin
                discovered.append(item[:-3])

        return discovered

    def load_plugin(self, plugin_name: str) -> bool:
        """Plugin yükle"""
        if plugin_name in self._plugins:
            return True

        try:
            plugin_path = os.path.join(self._plugins_dir, plugin_name)
            if os.path.isdir(plugin_path):
                # Paket plugin
                spec = importlib.util.spec_from_file_location(
                    plugin_name,
                    os.path.join(plugin_path, "__init__.py")
                )
            else:
                # Tek dosyalık plugin
                spec = importlib.util.spec_from_file_location(
                    plugin_name,
                    f"{plugin_path}.py"
                )

            if spec is None or spec.loader is None:
                return False

            module = importlib.util.module_from_spec(spec)
            sys.modules[plugin_name] = module
            spec.loader.exec_module(module)

            # Plugin bilgilerini al
            plugin_info = {
                "name": plugin_name,
                "module": module,
                "version": getattr(module, "__version__", "1.0.0"),
                "author": getattr(module, "__author__", "Bilinmiyor"),
                "description": getattr(module, "__description__", ""),
                "hooks": {},
            }

            # Hook'ları kaydet
            for hook_name in self._hooks.keys():
                hook_func = getattr(module, hook_name, None)
                if callable(hook_func):
                    plugin_info["hooks"][hook_name] = hook_func
                    self._hooks[hook_name].append(hook_func)

            # Plugin initialize fonksiyonunu çağır
            init_func = getattr(module, "initialize", None)
            if callable(init_func):
                init_func(self)

            self._plugins[plugin_name] = plugin_info
            print(f"[Plugin] {plugin_name} yüklendi")
            return True

        except Exception as e:
            print(f"[Plugin] {plugin_name} yüklenirken hata: {e}")
            return False

    def unload_plugin(self, plugin_name: str) -> bool:
            """Plugin'i kaldır"""
            if plugin_name not in self._plugins:
                return False

            try:
                plugin_info = self._plugins[plugin_name]
                module = plugin_info["module"]

                # Plugin finalize fonksiyonunu çağır
                finalize_func = getattr(module, "finalize", None)
                if callable(finalize_func):
                    finalize_func(self)

                # Hook'ları kaldır
                for hook_name, hook_func in plugin_info["hooks"].items():
                    if hook_name in self._hooks:
                        self._hooks[hook_name].remove(hook_func)

                # Modülü kaldır
                if plugin_name in sys.modules:
                    del sys.modules[plugin_name]

                del self._plugins[plugin_name]
                print(f"[Plugin] {plugin_name} kaldırıldı")
                return True

            except Exception as e:
                print(f"[Plugin] {plugin_name} kaldırılırken hata: {e}")
                return False

    def load_all_plugins(self):
        """Tüm pluginleri yükle"""
        discovered = self.discover_plugins()
        for plugin_name in discovered:
            self.load_plugin(plugin_name)

    def get_plugin_info(self, plugin_name: str) -> Dict[str, Any]:
        """Plugin bilgisini al"""
        return self._plugins.get(plugin_name, {})

    def get_all_plugins(self) -> List[Dict[str, Any]]:
        """Tüm plugin bilgilerini al"""
        return list(self._plugins.values())

    def trigger_hook(self, hook_name: str, *args, **kwargs):
        """Bir hook'u tetikle"""
        if hook_name not in self._hooks:
            return

        for hook_func in self._hooks[hook_name]:
            try:
                hook_func(*args, **kwargs)
            except Exception as e:
                print(f"[Plugin] Hook hatası ({hook_name}): {e}")

    def register_hook(self, hook_name: str, func: Callable):
        """Yeni bir hook kaydet"""
        if hook_name not in self._hooks:
            self._hooks[hook_name] = []
        self._hooks[hook_name].append(func)

    def create_plugin_template(self, plugin_name: str) -> bool:
        """Yeni plugin şablonu oluştur"""
        plugin_dir = os.path.join(self._plugins_dir, plugin_name)

        if os.path.exists(plugin_dir):
            return False

        os.makedirs(plugin_dir, exist_ok=True)

        # __init__.py
        init_content = f'''#!/usr/bin/env python3
"""
{plugin_name} Plugin
"""

__version__ = "1.0.0"
__author__ = "Yazar"
__description__ = "{plugin_name} plugin açıklaması"


def initialize(plugin_manager):
    """Plugin yüklendiğinde çağrılır"""
    print(f"{plugin_name} yüklendi!")


def finalize(plugin_manager):
    """Plugin kaldırıldığında çağrılır"""
    print(f"{plugin_name} kaldırıldı!")


def on_file_open(file_path, editor):
    """Dosya açıldığında çağrılır"""
    pass


def on_file_save(file_path, editor):
    """Dosya kaydedildiğinde çağrılır"""
    pass


def on_text_changed(text, editor):
    """Metin değiştirildiğinde çağrılır"""
    pass


def on_theme_change(theme_name):
    """Tema değiştirildiğinde çağrılır"""
    pass


def on_language_change(language):
    """Dil değiştirildiğinde çağrılır"""
    pass
'''

        with open(os.path.join(plugin_dir, "__init__.py"), "w", encoding="utf-8") as f:
            f.write(init_content)

        # README.md
        readme_content = f'''# {plugin_name} Plugin

{plugin_name} plugini için README.

## Kurulum

Bu plugin `plugins/` dizininde otomatik olarak keşfedilir.

## Kullanım

Plugin yüklendiğinde otomatik olarak etkinleşir.
'''

        with open(os.path.join(plugin_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(readme_content)

        print(f"[Plugin] {plugin_name} şablonu oluşturuldu")
        return True
