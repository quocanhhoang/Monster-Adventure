from dataclasses import dataclass


@dataclass(frozen=True)
class NotificationState:
    message: str
    alpha: int


class NotificationManager:
    FADE_IN_SECONDS = 0.3
    VISIBLE_SECONDS = 5.0
    FADE_OUT_SECONDS = 0.5
    COOLDOWN_SECONDS = 10.0

    def __init__(self):
        self._elapsed = 0.0
        self._cooldown_until = 0.0
        self._active_message: str | None = None
        self._active_elapsed = 0.0

    def notify(self, message: str) -> bool:
        if not message:
            raise ValueError("Notification message cannot be empty")
        if self._active_message is not None or self._elapsed < self._cooldown_until:
            return False

        self._active_message = message
        self._active_elapsed = 0.0
        self._cooldown_until = self._elapsed + self.COOLDOWN_SECONDS
        return True

    def update(self, dt: float) -> NotificationState | None:
        if dt < 0:
            raise ValueError("Notification time cannot move backwards")

        self._elapsed += dt
        if self._active_message is None:
            return None

        self._active_elapsed += dt
        fade_in_end = self.FADE_IN_SECONDS
        visible_end = fade_in_end + self.VISIBLE_SECONDS
        fade_out_end = visible_end + self.FADE_OUT_SECONDS

        if self._active_elapsed >= fade_out_end:
            self._active_message = None
            self._active_elapsed = 0.0
            return None
        if self._active_elapsed < fade_in_end:
            alpha = round(255 * self._active_elapsed / fade_in_end)
        elif self._active_elapsed < visible_end:
            alpha = 255
        else:
            fade_out_progress = (
                self._active_elapsed - visible_end
            ) / self.FADE_OUT_SECONDS
            alpha = round(255 * (1.0 - fade_out_progress))

        return NotificationState(self._active_message, alpha)
