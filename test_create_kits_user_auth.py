import data
import sender_stand_request



# Звягин Александр, 43-я когорта — Финальный проект. Инженер по тестированию плюс
def test_get_order_by_track_success():
    response = sender_stand_request.post_new_order(data.order_body)
    track_response = response.json()["track"]
    order_response = sender_stand_request.get_new_order(track_response)
    assert order_response.status_code == 200
