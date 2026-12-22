"""Master volume of the default speakers (Windows only, through Pycaw)."""


def get_volume_control():
    """Return the volume interface, or None when it is not available."""
    try:
        from ctypes import POINTER, cast

        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

        speakers = AudioUtilities.GetSpeakers()
        # Recent Pycaw versions return a device that exposes the volume directly
        if hasattr(speakers, "EndpointVolume"):
            return speakers.EndpointVolume
        interface = speakers.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        return cast(interface, POINTER(IAudioEndpointVolume))
    except Exception:
        return None
