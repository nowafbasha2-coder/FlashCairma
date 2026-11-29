from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.utils import platform
from plyer import flash


class FlashlightApp(App):
    def build(self):
        self.is_on = False

        # طلب صلاحية الكاميرا تلقائياً على هواتف أندرويد الحديثة
        if platform == "android":
            from android.permissions import Permission, request_permissions

            request_permissions([Permission.CAMERA])

        layout = BoxLayout(padding=50)

        self.btn = Button(
            text="Turn ON",
            font_size=40,
            bold=True,
            background_normal="",
            background_color=(0.2, 0.2, 0.2, 1),
            color=(1, 1, 1, 1),
        )
        self.btn.bind(on_press=self.toggle_flash)
        layout.add_widget(self.btn)
        return layout

    def toggle_flash(self, instance):
        try:
            if not self.is_on:
                flash.on()
                self.is_on = True
                self.btn.text = "Turn OFF"
                self.btn.background_color = (1, 0.8, 0, 1)  # أصفر
                self.btn.color = (0, 0, 0, 1)  # نص أسود
            else:
                flash.off()
                self.is_on = False
                self.btn.text = "Turn ON"
                self.btn.background_color = (0.2, 0.2, 0.2, 1)  # رمادي داكن
                self.btn.color = (1, 1, 1, 1)  # نص أبيض
        except Exception as e:
            self.btn.text = f"Error:\n{e}"
            self.btn.font_size = 20

    def on_pause(self):
        return True

    def on_stop(self):
        # إطفاء الفلاش تلقائياً عند إغلاق التطبيق
        if self.is_on:
            try:
                flash.off()
            except Exception:
                pass


if __name__ == "__main__":
    FlashlightApp().run()