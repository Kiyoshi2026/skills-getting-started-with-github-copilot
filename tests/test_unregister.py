from src.app import activities


def test_unregister_participant_success(client):
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    response = client.delete(
        f"/activities/{activity_name}/participants",
        params={"email": email},
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Unregistered {email} from {activity_name}"
    }
    assert email not in activities[activity_name]["participants"]


def test_unregister_participant_not_found_returns_404(client):
    response = client.delete(
        "/activities/Chess Club/participants",
        params={"email": "not.registered@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found in this activity"


def test_unregister_activity_not_found_returns_404(client):
    response = client.delete(
        "/activities/Unknown Club/participants",
        params={"email": "student@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_then_signup_again_is_allowed(client):
    activity_name = "Chess Club"
    email = "daniel@mergington.edu"

    unregister_response = client.delete(
        f"/activities/{activity_name}/participants",
        params={"email": email},
    )

    signup_response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    assert unregister_response.status_code == 200
    assert signup_response.status_code == 200
    assert email in activities[activity_name]["participants"]
