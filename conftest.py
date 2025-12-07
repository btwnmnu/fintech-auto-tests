import os
import time
import pytest
from pathlib import Path

from services.auth_api import AuthClient
from services.wallet_api import WalletClient
from services.money_request_api import RequestClient
from services.transaction_api import TransactionClient
from utils.data_generators import generate_user_data


@pytest.fixture()
def auth_client():
    return AuthClient()


@pytest.fixture()
def wallet_client():
    return WalletClient()


@pytest.fixture()
def transaction_client():
    return TransactionClient()


@pytest.fixture()
def money_request_client():
    return RequestClient()


@pytest.fixture()
def reg_new_user(auth_client):
    user_info = generate_user_data()
    auth_client.register(
        username=user_info['username'],
        password=user_info['password'],
        email=user_info['email'],
        full_name=user_info['full_name']
    )
    user_info['access_token'] = auth_client.login(user_info['username'], user_info['password']).json()["access_token"]
    return user_info


@pytest.fixture(scope="function")
def browser_context_args(browser_context_args, request):
    """
    Configure browser context to record videos for UI tests.
    Videos are saved to videos/ directory.
    """
    # Only record videos for UI tests
    if "ui" in request.keywords:
        # Create videos directory if it doesn't exist
        videos_dir = Path("videos")
        videos_dir.mkdir(exist_ok=True)
        
        # Add video recording to context args
        return {
            **browser_context_args,
            "record_video_dir": str(videos_dir),
            "record_video_size": {"width": 1280, "height": 720}
        }
    return browser_context_args


@pytest.fixture(scope="function", autouse=True)
def handle_video_recording(context, request):
    """
    Handle video file naming and Allure attachment after test execution.
    This fixture runs automatically after each test.
    """
    yield
    
    # Only process videos for UI tests
    if "ui" in request.keywords:
        videos_dir = Path("videos")
        
        # Wait a moment for video to be finalized after context closes
        time.sleep(0.5)
        
        if videos_dir.exists():
            try:
                # Check if context has video attribute
                if hasattr(context, 'video') and context.video:
                    video_file = context.video.path()
                else:
                    # If video attribute not available, find the most recent video file
                    video_files = list(videos_dir.glob("*.webm"))
                    if not video_files:
                        return
                    video_file = str(max(video_files, key=lambda p: p.stat().st_mtime))
                
                if video_file and os.path.exists(video_file):
                    # Generate video filename from test name
                    test_name = request.node.name.replace("test_", "").replace("[", "_").replace("]", "_")
                    final_video_path = videos_dir / f"{test_name}.webm"
                    
                    # Rename video file to match test name
                    if os.path.basename(video_file) != final_video_path.name:
                        if final_video_path.exists():
                            os.remove(final_video_path)
                        os.rename(video_file, final_video_path)
                    
                    # Attach video to Allure report if available
                    try:
                        import allure
                        allure.attach.file(
                            str(final_video_path),
                            name="Test Execution Video",
                            attachment_type=allure.attachment_type.WEBM
                        )
                    except (ImportError, AttributeError):
                        pass
            except Exception:
                # Silently fail if video processing has issues
                pass
