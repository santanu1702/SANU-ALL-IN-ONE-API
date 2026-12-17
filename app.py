from collections import OrderedDict
import base64
from datetime import datetime
import json
import random
import time

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from flask import Flask, jsonify, request
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

_sym_db = _symbol_database.Default()
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(
    b'\n\ndata.proto\"\xbb\x01\n\x04\x44\x61ta\x12\x0f\n\x07\x66ield_2\x18\x02 \x01(\x05\x12\x1e\n\x07\x66ield_5\x18\x05 \x01(\x0b\x32\r.EmptyMessage\x12\x1e\n\x07\x66ield_6\x18\x06 \x01(\x0b\x32\r.EmptyMessage\x12\x0f\n\x07\x66ield_8\x18\x08 \x01(\t\x12\x0f\n\x07\x66ield_9\x18\t \x01(\x05\x12\x1f\n\x08\x66ield_11\x18\x0b \x01(\x0b\x32\r.EmptyMessage\x12\x1f\n\x08\x66ield_12\x18\x0c \x01(\x0b\x32\r.EmptyMessage\"\x0e\n\x0c\x45mptyMessageb\x06proto3'
)

_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, "data_pb2", _globals)

if _descriptor._USE_C_DESCRIPTORS is False:
    DESCRIPTOR._options = None
    _globals["_DATA"]._serialized_start = 15
    _globals["_DATA"]._serialized_end = 202
    _globals["_EMPTYMESSAGE"]._serialized_start = 204
    _globals["_EMPTYMESSAGE"]._serialized_end = 218

Data = _sym_db.GetSymbol("Data")
EmptyMessage = _sym_db.GetSymbol("EmptyMessage")

xK = b"4>!?DMF*4U+:T$.4"
xV = b"tru1*eN!tIC.b}j~"
KEY = xK
IV = xV
xF = KEY
xFI = IV

xOBB = "OB56"
xCLV = "1.135.3"
xLGSU = "https://loginbp.ppmainecoonghj.com"
xCLU = "https://clientbp.ppmainecoonghj.com"
DEV = "xAlInAs"

xField108 = (
    "47475245010101007a020000cff8833a5bee5906e5491c638e6fa114a744e3e5e131eac82310"
    "a768847fb8358a817489c1945625a1344568c754ead36f88f25313b5749eecaaaa3a81f91d6bf2"
    "efab57aec61f459261933d46ac0835f156906845d2bf0a36bc2dcbfaecd52f398451f027a960103"
    "c56929296c279bb428a2fb877d51a453853da6dae08a5cf7177ff990b78adcf8e13e4ec37ba9d65"
    "73f3fcbb33f24c455cdf062fec3ff9c2f920dbec40bd27f1703dbf258c6a335cfcc6a1da0ea6d8f1"
    "398c3c30cb71664fda515b81ea574bd5e9d17e0f4893a1fcbc9ad0397476ae29c6181d6bdaaef513"
    "9dda6120f23ba15654edbbf9b656ad8892debe8e2ca14be60c59ef8e02af8521c3fc7b6ca72be69a0"
    "124992a6149ce372031053a0de911d0b69fdab5eb3111e7bca4214ec70c770dce025496730de0e06"
    "74e3a9574872596193b399aa4ac78a77ba91499bb9eddd50d5bb76b74ed9bb34ffddfad145caa8c62"
    "7e09b1b9845c71a38bc4b8551d706a8bcb7906a1db46a8e28b93110e64aafe19c65fca22871b347a1"
    "bb1274ef34aa3dca5a13538039969970023565968470f021627f84062e8d6a86a527fd61e8bf0e5fe"
    "6a76a06bf338f4369ab0ebe1f1968d814ced7504ccc7fe6af86bb1eb3a2e243ededc38d72b41b414c3"
    "98500d3132147b991c589cd1096b1d3d777c2cfae8076f044e1812cdfc645af4eeacaa57ebc8636ae5"
    "390c52b7206754ed5674b94cdf124878f56682cfc10b4c9c2695a74afb63a47b106ad76688cf936554"
    "d9dca3bcf20da3c5f52842dc7449c32c4323bb748753eb5839303c482e3b25471ab4f75c507354a478f"
    "1f0c6cab601d4e63653c5bc756dd5cd687d47b0825bda0b728faef36a9db60cd2e8e2dfe001a94fc5f"
    "7773117c13ca7d97ea3578ef3933ce6db8f5394665aebebd4ea34b7e009744519255da18e0e8c11cd3e54"
)


def log_info(message):
    print(f"[INFO] {message}")


def log_error(message):
    print(f"[ERROR] {message}")


def log_debug(message):
    print(f"[DEBUG] {message}")


def add_signature(response_data):
    if isinstance(response_data, dict):
        response_data["Dev"] = DEV
    return response_data


def EnV_VaRiAnT(n):
    val = max(0, int(n))
    d = bytearray()
    while True:
        b = val & 0x7F
        val >>= 7
        if val:
            b |= 0x80
        d.append(b)
        if not val:
            break
    return bytes(d)


def ProToBuF(Fields):
    p = bytearray()
    for f, v in Fields.items():
        if isinstance(v, bool):
            p.extend(EnV_VaRiAnT((f << 3) | 0))
            p.extend(EnV_VaRiAnT(1 if v else 0))
        elif isinstance(v, int):
            p.extend(EnV_VaRiAnT((f << 3) | 0))
            p.extend(EnV_VaRiAnT(v))
        elif isinstance(v, str):
            d = v.encode("utf-8")
            p.extend(EnV_VaRiAnT((f << 3) | 2))
            p.extend(EnV_VaRiAnT(len(d)))
            p.extend(d)
        elif isinstance(v, (bytes, bytearray)):
            d = bytes(v)
            p.extend(EnV_VaRiAnT((f << 3) | 2))
            p.extend(EnV_VaRiAnT(len(d)))
            p.extend(d)
    return bytes(p)


def Read_VaRiAnT(data, pos):
    result = 0
    shift = 0
    while pos < len(data):
        b = data[pos]
        pos += 1
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            break
        shift += 7
    return result, pos


def Parse_ProToBuF(data):
    fields = {}
    pos = 0
    n = len(data)
    while pos < n:
        try:
            key, pos = Read_VaRiAnT(data, pos)
        except Exception:
            break
        fn = key >> 3
        wt = key & 0x07
        try:
            if wt == 0:
                val, pos = Read_VaRiAnT(data, pos)
            elif wt == 2:
                ln, pos = Read_VaRiAnT(data, pos)
                if ln < 0 or pos + ln > n:
                    break
                val = data[pos : pos + ln]
                pos += ln
            elif wt == 5:
                if pos + 4 > n:
                    break
                val = data[pos : pos + 4]
                pos += 4
            elif wt == 1:
                if pos + 8 > n:
                    break
                val = data[pos : pos + 8]
                pos += 8
            else:
                break
        except Exception:
            break
        fields.setdefault(fn, []).append(val)
    return fields


def Ua():
    versions = [
        "4.0.18P6", "4.0.19P7", "4.0.20P1", "4.1.0P3", "4.1.5P2",
        "4.2.1P8", "4.2.3P1", "5.0.1B2", "5.0.2P4", "5.1.0P1",
        "5.2.0B1", "5.2.5P3", "5.3.0B1", "5.3.2P2", "5.4.0P1",
        "5.4.3B2", "5.5.0P1", "5.5.2P3",
    ]
    return random.choice(versions)


def PyL(access_token, open_id):
    payload_fields = {}
    payload_fields[3] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    payload_fields[4] = "free fire"
    payload_fields[5] = 1
    payload_fields[7] = xCLV
    payload_fields[8] = "Android OS 14 / API-34 (UP1A.231005.007/V816.0.15.0.UNQMIXM)"
    payload_fields[9] = "Handheld"
    payload_fields[10] = "Mobilis"
    payload_fields[11] = "WIFI"
    payload_fields[12] = 1280
    payload_fields[13] = 720
    payload_fields[14] = "240"
    payload_fields[15] = "x86-64 SSE3 SSE4.1 SSE4.2 AVX | 2865 | 4"
    payload_fields[16] = 7971
    payload_fields[17] = "Adreno (TM) 750"
    payload_fields[18] = "OpenGL ES 3.1 v1"
    payload_fields[19] = "Google|9cc73f7a-91f6-40f6-87ec-5b67e597eb8c"
    payload_fields[20] = f"{random.randint(103, 223)}.{random.randint(10, 250)}.{random.randint(10, 250)}.{random.randint(10, 250)}"
    payload_fields[21] = "ar"
    payload_fields[22] = open_id
    payload_fields[23] = "4"
    payload_fields[24] = "Handheld"
    payload_fields[25] = "Xiaomi 2210132C"
    payload_fields[26] = "ME"
    payload_fields[29] = access_token
    payload_fields[30] = 1
    payload_fields[41] = "Mobilis"
    payload_fields[42] = "WIFI"
    payload_fields[57] = "7428b253defc164018c604a1ebbfebdf"
    payload_fields[60] = 51606
    payload_fields[61] = 48000
    payload_fields[62] = 2519
    payload_fields[63] = 726
    payload_fields[64] = 24030
    payload_fields[65] = 28234
    payload_fields[66] = 50282
    payload_fields[67] = 51606
    payload_fields[73] = 2
    payload_fields[74] = "/data/app/com.dts.freefireth-IvlePL3CBy1rVOMJGfd-wA==/lib/arm64"
    payload_fields[76] = 1
    payload_fields[77] = "2005116b63d621a3d42d55a46afff998|/data/app/com.dts.freefireth-IvlePL3CBy1rVOMJGfd-wA==/base.apk"
    payload_fields[78] = 3
    payload_fields[79] = 2
    payload_fields[81] = "64"
    payload_fields[83] = "2019121489"
    payload_fields[85] = 3
    payload_fields[86] = "OpenGLES2"
    payload_fields[87] = 4095
    payload_fields[88] = 4
    payload_fields[89] = b"FwQVTgUPX1UaUllDDwcWCRBpWAUOUgsvA1snWlBaO1kFYg=="
    payload_fields[92] = 7210
    payload_fields[93] = "android"
    payload_fields[94] = "KqsHT60SZJ2vbUIUIKXlL1vAhOPCowY+c96F3FQ1xVV6FLAULrqvG8rcurMU2tygUYH9ae+rcUYyH9rNoJ/pdHo7KP0="
    payload_fields[95] = 21111207
    payload_fields[96] = '{"cur_rate":null,"support_etc2":false}'
    payload_fields[97] = 1
    payload_fields[98] = 1
    payload_fields[99] = "4"
    payload_fields[100] = "4"
    payload_fields[102] = bytes.fromhex("42501612005d5e004a570f445e07160e4a6e0f020f5d0f7d5c0f7c0b535d6d0f0262")
    payload_fields[104] = 43321
    payload_fields[105] = 1
    payload_fields[106] = "https://dl.ak.freefiremobile.com/live/ABHotUpdates/|https://core-ak.freefiremobile.com/live/ABHotUpdates/|6a424c8e961f5b2ca2bb70259b5a2685"
    payload_fields[107] = "1.108e74e66cea27d2"
    payload_fields[108] = bytes.fromhex(xField108)
    return AES.new(KEY, AES.MODE_CBC, IV).encrypt(pad(ProToBuF(payload_fields), 16))


def Strip_MajorLogin_Prefix(body):
    if not body or len(body) <= 64:
        return body
    try:
        if 8 in Parse_ProToBuF(body):
            return body
    except Exception:
        pass
    try:
        if 8 in Parse_ProToBuF(body[64:]):
            return body[64:]
    except Exception:
        pass
    return body[64:]


def GeT_AccEss(uid, password):
    url = "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant"
    headers = {"User-Agent": Ua(), "Content-Type": "application/json; charset=utf-8"}
    r = requests.post(
        url,
        headers=headers,
        json={
            "client_id": 100067,
            "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
            "client_type": 2,
            "device_id": "",
            "password": str(password).strip(),
            "response_type": "token",
            "uid": int(str(uid).strip()),
        },
        verify=False,
        timeout=15,
    )
    log_info(f"Get access => {r.status_code}")
    if r.status_code not in (200, 201):
        return None
    try:
        j = r.json()
    except Exception:
        return None
    if j.get("code") != 0:
        return None
    data = j.get("data") or {}
    if not data.get("access_token") or not data.get("open_id"):
        return None
    return {
        "access_token": data.get("access_token"),
        "open_id": data.get("open_id"),
        "refresh_token": data.get("refresh_token", "N/A"),
        "expires_in": data.get("expires_in", "N/A"),
        "scope": data.get("scope", "N/A"),
        "raw": j,
    }


def MajorLogin(payload):
    url = f"{xLGSU}/MajorLogin"
    headers = {
        "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "Accept-Encoding": "identity",
        "X-GA-SV": str(int(time.time())),
        "Authorization": "Bearer",
        "X-GA": "v1 1",
        "ReleaseVersion": xOBB,
        "Content-Type": "application/x-www-form-urlencoded",
        "X-Unity-Version": "2018.4.12f1",
        "Host": "loginbp.ppmainecoonghj.com",
    }
    r = requests.post(url, headers=headers, data=payload, verify=False, timeout=15)
    log_info(f"MajorLogin => {r.status_code}")
    if r.status_code not in (200, 201):
        log_error(f"MajorLogin => {r.status_code} | {r.content[:120]!r}")
        return None
    return r.content if r.content else None


def encrypt_api(plain_text):
    raw = bytes.fromhex(plain_text)
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    return cipher.encrypt(pad(raw, AES.block_size)).hex()


def encrypt_friend_payload(hex_data):
    raw = bytes.fromhex(hex_data)
    cipher = AES.new(xF, AES.MODE_CBC, xFI)
    return cipher.encrypt(pad(raw, AES.block_size))


def encode_id(number):
    return EnV_VaRiAnT(int(number)).hex()


def decode_jwt(token):
    try:
        parts = token.split(".")
        if len(parts) != 3:
            return None
        payload = parts[1]
        padding = 4 - len(payload) % 4
        if padding != 4:
            payload += "=" * padding
        decoded_bytes = base64.urlsafe_b64decode(payload)
        return json.loads(decoded_bytes)
    except Exception as e:
        log_error(f"Error decoding JWT: {e}")
        return None


def get_server_from_region(region):
    server_mapping = {
        "EUROPE": "Europe Server",
        "ASIA": "Asia Server",
        "MIDDLE_EAST": "Middle East Server",
        "ME": "Middle East Server",
        "NORTH_AMERICA": "North America Server",
        "SOUTH_AMERICA": "South America Server",
    }
    return server_mapping.get(region, f"Unknown Server ({region})")


def perform_login_jwt(access_token, open_id):
    login_payload = PyL(access_token, open_id)
    ml = MajorLogin(login_payload)
    if not ml:
        return None, xCLU
    body = Strip_MajorLogin_Prefix(ml)
    parsed = Parse_ProToBuF(body)
    jwt_raw = parsed.get(8)
    if not jwt_raw:
        log_error("JWT field (8) missing in MajorLogin response.")
        return None, xCLU
    jwt_val = jwt_raw[0]
    jwt_token = jwt_val.decode(errors="ignore").strip() if isinstance(jwt_val, bytes) else str(jwt_val).strip()
    if not jwt_token:
        return None, xCLU

    url_raw = parsed.get(10)
    client_url = xCLU
    if url_raw:
        u_val = url_raw[0]
        u_str = (u_val.decode(errors="ignore") if isinstance(u_val, bytes) else str(u_val)).strip()
        if u_str:
            client_url = u_str if u_str.startswith(("http://", "https://")) else f"https://{u_str}"
    return jwt_token, client_url.rstrip("/")


def get_jwt_direct(uid, password):
    td = GeT_AccEss(uid, password)
    if not td:
        return None, None, "Failed to obtain access_token from Garena"
    jwt_token, client_url = perform_login_jwt(td["access_token"], td["open_id"])
    if jwt_token:
        return jwt_token, client_url, None
    return None, client_url, "Failed to convert access_token to JWT via MajorLogin"


def get_jwt_from_access_token_only(access_token):
    headers = {
        "Host": "100067.connect.garena.com",
        "User-Agent": Ua(),
        "Accept-Encoding": "gzip, deflate, br",
    }
    inspect_url = f"https://100067.connect.garena.com/oauth/token/inspect?token={access_token}"
    response = requests.get(inspect_url, headers=headers, verify=False, timeout=30)
    if response.status_code == 200:
        inspect_data = response.json()
        open_id = inspect_data.get("open_id")
        if open_id:
            jwt_token, client_url = perform_login_jwt(access_token, open_id)
            if jwt_token:
                return jwt_token, client_url, None
            return None, client_url, "Failed to convert access_token to JWT via MajorLogin"
        return None, xCLU, "Failed to extract open_id from access_token"
    return None, xCLU, f"Invalid access_token: {response.status_code}"


def update_bio_with_jwt(jwt_token, new_bio, client_url=xCLU):
    try:
        data = Data()
        data.field_2 = 17
        data.field_5.CopyFrom(EmptyMessage())
        data.field_6.CopyFrom(EmptyMessage())
        data.field_8 = new_bio
        data.field_9 = 1
        data.field_11.CopyFrom(EmptyMessage())
        data.field_12.CopyFrom(EmptyMessage())

        data_bytes = data.SerializeToString()
        padded_data = pad(data_bytes, AES.block_size)
        cipher = AES.new(KEY, AES.MODE_CBC, IV)
        encrypted_data = cipher.encrypt(padded_data)

        base_url = (client_url or xCLU).rstrip("/")
        host = base_url.split("://", 1)[1].split("/", 1)[0]
        game_api_url = f"{base_url}/UpdateSocialBasicInfo"
        headers = {
            "Expect": "100-continue",
            "Authorization": f"Bearer {jwt_token}",
            "X-Unity-Version": "2018.4.12f1",
            "X-GA": "v1 1",
            "ReleaseVersion": xOBB,
            "Content-Type": "application/x-www-form-urlencoded",
            "X-GA-SV": str(int(time.time())),
            "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
            "Host": host,
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip",
        }

        game_response = requests.post(game_api_url, headers=headers, data=encrypted_data, verify=False, timeout=10)
        if game_response.status_code == 200:
            return True, "Bio changed successfully"
        return False, f"Failed to update bio: {game_response.status_code}"
    except Exception as e:
        return False, f"Error updating bio: {str(e)}"


@app.route("/")
def home():
    response_data = {
        "status": "DONE",
        "version": xOBB,
        "xCLV": xCLV,
        "features": {
            "bio_update": "ChAnGe BiO",
            "friend_list": "GeT FrienD LisT",
            "add_friend": "Add FrieNd",
            "remove_friend": "DeLetEd FrienD",
            "get_token": "GeT ToKeN",
        },
        "endpoints": {
            "bio": "/bio?access=TOKEN&new_bio=TEXT",
            "bio_credentials": "/bio?uid=ID&password=PASS&new_bio=TEXT",
            "friends": "/friends/JWT_TOKEN",
            "add_friend": "/add/UID/PASSWORD/FRIEND_ID",
            "remove_friend": "/remove/UID/PASSWORD/FRIEND_ID",
            "get_token": "/get?uid=ID&password=PASS",
            "get_jwt": "/get_jwt?uid=ID&password=PASS",
            "decode_token": "/decode_token?token=JWT_TOKEN",
        },
    }
    return jsonify(add_signature(response_data))


@app.route("/bio", methods=["GET"])
def handle_bio_request():
    try:
        access = request.args.get("access")
        uid = request.args.get("uid")
        password = request.args.get("password")
        new_bio = request.args.get("new_bio")

        jwt_token = None
        client_url = xCLU
        error_message = None

        if access:
            log_debug(f"access token usage: {access[:20]}...")
            jwt_token, client_url, error_message = get_jwt_from_access_token_only(access)
        elif uid and password:
            log_debug(f"uid usage: {uid}, password: {password[:5]}...")
            jwt_token, client_url, error_message = get_jwt_direct(uid, password)
        else:
            return jsonify(add_signature({"error": "You must provide either an access token or a UID and password"})), 400

        if not jwt_token:
            return jsonify(add_signature({"error": error_message})), 400

        if not new_bio:
            return jsonify(add_signature({"message": "Token obtained successfully", "token": jwt_token}))

        success, message = update_bio_with_jwt(jwt_token, new_bio, client_url=client_url)
        if success:
            return jsonify(add_signature({"message": message, "bio": new_bio}))
        return jsonify(add_signature({"error": message})), 400

    except Exception as e:
        log_error(f"Error in handle_bio_request: {str(e)}")
        return jsonify(add_signature({"error": f"An error occurred: {str(e)}"})), 500


@app.route("/get_jwt", methods=["GET"])
def get_token_only():
    try:
        access = request.args.get("access")
        uid = request.args.get("uid")
        password = request.args.get("password")

        jwt_token = None
        error_message = None

        if access:
            jwt_token, _, error_message = get_jwt_from_access_token_only(access)
        elif uid and password:
            jwt_token, _, error_message = get_jwt_direct(uid, password)
        else:
            return jsonify(add_signature({"error": "You must provide either an access token or a UID and password"})), 400

        if not jwt_token:
            return jsonify(add_signature({"error": error_message})), 400

        return jsonify(add_signature({"message": "Token obtained successfully", "token": jwt_token}))

    except Exception as e:
        log_error(f"Error in get_token_only: {str(e)}")
        return jsonify(add_signature({"error": f"An error occurred: {str(e)}"})), 500


@app.route("/friends/<path:jwt>", methods=["GET"])
def friend_list(jwt):
    if not jwt or jwt.count(".") != 2:
        return jsonify(add_signature({"status": "error", "message": "Invalid JWT"})), 400

    headers = {
        "Expect": "100-continue",
        "Authorization": f"Bearer {jwt}",
        "X-Unity-Version": "2018.4.12f1",
        "X-GA": "v1 1",
        "ReleaseVersion": xOBB,
        "Content-Type": "application/octet-stream",
        "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "Connection": "close",
        "Accept-Encoding": "gzip, deflate, br",
    }

    payload_hex = "080110011001"
    encrypted_payload = encrypt_friend_payload(payload_hex)

    try:
        r = requests.post(
            f"{xCLU}/GetFriend",
            headers=headers,
            data=encrypted_payload,
            timeout=15,
            verify=False,
        )

        if r.status_code != 200:
            return jsonify(
                add_signature({"status": "error", "message": "Free Fire server error", "code": r.status_code})
            ), 502

        decrypted_body = r.content
        try:
            unp = unpad(AES.new(xF, AES.MODE_CBC, xFI).decrypt(r.content), AES.block_size)
            if unp:
                decrypted_body = unp
        except Exception:
            pass

        class Friends:
            def __init__(self):
                self.field1 = []

            def ParseFromString(self, data):
                pos = 0
                n = len(data)
                while pos < n:
                    tag, pos = Read_VaRiAnT(data, pos)
                    field_number = tag >> 3
                    wire_type = tag & 0x07

                    if wire_type == 2:
                        length, pos = Read_VaRiAnT(data, pos)
                        if length < 0 or pos + length > n:
                            break
                        value = data[pos : pos + length]
                        pos += length

                        if field_number == 1:
                            friend_obj = OrderedDict()
                            sub_pos = 0
                            sub_n = len(value)
                            while sub_pos < sub_n:
                                sub_tag, sub_pos = Read_VaRiAnT(value, sub_pos)
                                sub_field_num = sub_tag >> 3
                                sub_wire_type = sub_tag & 0x07

                                if sub_wire_type == 0:
                                    varint, sub_pos = Read_VaRiAnT(value, sub_pos)
                                    if sub_field_num == 1:
                                        friend_obj["ID"] = str(varint)
                                elif sub_wire_type == 2:
                                    sub_len, sub_pos = Read_VaRiAnT(value, sub_pos)
                                    if sub_len < 0 or sub_pos + sub_len > sub_n:
                                        break
                                    string_value = value[sub_pos : sub_pos + sub_len].decode("utf-8", errors="ignore")
                                    sub_pos += sub_len
                                    friend_obj[f"field_{sub_field_num}"] = string_value
                                else:
                                    break

                            self.field1.append(friend_obj)
                    elif wire_type == 0:
                        _, pos = Read_VaRiAnT(data, pos)
                    else:
                        break

        pb = Friends()
        pb.ParseFromString(decrypted_body)

        raw_list = []
        for entry in pb.field1:
            uid = str(entry.get("ID", "unknown"))
            name = "unknown"
            for k, v in entry.items():
                if isinstance(v, str) and k != "ID":
                    name = v
                    break
            raw_list.append({"uid": uid, "name": name})

        if not raw_list:
            return jsonify(
                add_signature(
                    {"friends_count": 0, "friends_list": [], "my_info": None, "status": "success", "timestamp": int(time.time())}
                )
            )

        my_info = raw_list[-1]
        friends_list = raw_list[:-1]

        return jsonify(
            add_signature(
                {
                    "friends_count": len(friends_list),
                    "friends_list": friends_list,
                    "my_info": my_info,
                    "status": "success",
                    "timestamp": int(time.time()),
                }
            )
        )

    except Exception as e:
        return jsonify(add_signature({"status": "error", "message": "Friend list failed", "details": str(e)})), 500


@app.route("/add/<uid>/<password>/<friend_id>", methods=["GET"])
def add_friend(uid, password, friend_id):
    jwt_token, client_url, _ = get_jwt_direct(uid, password)
    if not jwt_token:
        return jsonify(add_signature({"error": "Failed to obtain JWT", "status": "error"})), 401

    enc_id = encode_id(friend_id)
    payload = f"08a7c4839f1e10{enc_id}1801"
    enc_data = encrypt_api(payload)

    try:
        base_url = (client_url or xCLU).rstrip("/")
        response = requests.post(
            f"{base_url}/RequestAddingFriend",
            headers={
                "Authorization": f"Bearer {jwt_token}",
                "X-Unity-Version": "2018.4.12f1",
                "X-GA": "v1 1",
                "ReleaseVersion": xOBB,
                "Content-Type": "application/x-www-form-urlencoded",
                "X-GA-SV": str(int(time.time())),
                "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
                "Connection": "close",
                "Accept-Encoding": "gzip, deflate, br",
            },
            data=bytes.fromhex(enc_data),
            verify=False,
            timeout=10,
        )

        if response.status_code == 200:
            return jsonify(
                add_signature(
                    {
                        "status": "success",
                        "message": "Friend request sent successfully",
                        "details": {
                            "friend_id": friend_id,
                            "response_code": response.status_code,
                            "server_response": response.text,
                        },
                    }
                )
            )
        return jsonify(
            add_signature(
                {
                    "status": "error",
                    "message": "Failed to send friend request",
                    "details": {"response_code": response.status_code, "server_response": response.text},
                }
            )
        )

    except Exception as e:
        return jsonify(
            add_signature({"status": "error", "message": "An error occurred while trying to send the friend request", "error_details": str(e)})
        ), 500


@app.route("/remove/<uid>/<password>/<friend_id>", methods=["GET"])
def remove_friend(uid, password, friend_id):
    jwt_token, client_url, _ = get_jwt_direct(uid, password)
    if not jwt_token:
        return jsonify(add_signature({"error": "Failed to obtain JWT", "status": "error"})), 401

    enc_id = encode_id(friend_id)
    payload = f"08a7c4839f1e10{enc_id}1802"
    enc_data = encrypt_api(payload)

    try:
        base_url = (client_url or xCLU).rstrip("/")
        response = requests.post(
            f"{base_url}/RemoveFriend",
            headers={
                "Authorization": f"Bearer {jwt_token}",
                "X-Unity-Version": "2018.4.12f1",
                "X-GA": "v1 1",
                "ReleaseVersion": xOBB,
                "Content-Type": "application/x-www-form-urlencoded",
                "X-GA-SV": str(int(time.time())),
                "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
                "Connection": "close",
                "Accept-Encoding": "gzip, deflate, br",
            },
            data=bytes.fromhex(enc_data),
            verify=False,
            timeout=10,
        )

        if response.status_code == 200:
            return jsonify(
                add_signature(
                    {
                        "status": "success",
                        "message": "Player successfully removed from the friend list",
                        "details": {
                            "friend_id": friend_id,
                            "response_code": response.status_code,
                            "server_response": response.text,
                        },
                    }
                )
            )
        return jsonify(
            add_signature(
                {
                    "status": "error",
                    "message": "Failed to remove the player",
                    "details": {"response_code": response.status_code, "server_response": response.text},
                }
            )
        )

    except Exception as e:
        return jsonify(
            add_signature({"status": "error", "message": "An error occurred while trying to remove the friend", "error_details": str(e)})
        ), 500


@app.route("/get", methods=["GET"])
def check_token():
    try:
        uid = request.args.get("uid")
        password = request.args.get("password")

        if not uid or not password:
            return jsonify(add_signature({"status": "error", "message": "Missing uid or password parameter"}))

        td = GeT_AccEss(uid, password)
        if not td:
            return jsonify(add_signature({"status": "error", "message": "Failed to get access_token from Garena"}))

        token, client_url = perform_login_jwt(td["access_token"], td["open_id"])
        if not token:
            return jsonify(add_signature({"status": "failure", "message": "Failed to generate token"}))

        token_data = decode_jwt(token)
        access_token_garena = td["access_token"]

        if token_data:
            account_id = token_data.get("account_id", "N/A")
            nickname = token_data.get("nickname", "N/A")
            noti_region = token_data.get("noti_region", "N/A")
            lock_region = token_data.get("lock_region", "N/A")
            external_id = token_data.get("external_id", "N/A")
            country_code = token_data.get("country_code", "N/A")
            external_uid = token_data.get("external_uid", "N/A")

            exp_timestamp = token_data.get("exp", "N/A")
            exp_date = "N/A"
            if exp_timestamp != "N/A":
                try:
                    exp_date = datetime.fromtimestamp(exp_timestamp).strftime("%Y-%m-%d %H:%M:%S")
                except Exception:
                    exp_date = str(exp_timestamp)

            server = get_server_from_region(lock_region or noti_region)

            return jsonify(
                add_signature(
                    {
                        "status": "success",
                        "token": token,
                        "access_token": access_token_garena,
                        "client_url": client_url,
                        "account_info": {
                            "account_id": account_id,
                            "uid": uid,
                            "password": password,
                            "external_uid": external_uid,
                            "nickname": nickname,
                            "server": server,
                            "region": lock_region or noti_region,
                            "country_code": country_code,
                            "external_id": external_id,
                            "token_expiry": exp_date,
                        },
                        "garena_tokens": {
                            "access_token": access_token_garena,
                            "open_id": td["open_id"],
                            "refresh_token": td["refresh_token"],
                            "expires_in": td["expires_in"],
                            "scope": td["scope"],
                        },
                        "decoded_token": token_data,
                        "response_data": td["raw"],
                    }
                )
            )

        return jsonify(
            add_signature(
                {
                    "status": "success",
                    "token": token,
                    "access_token": access_token_garena,
                    "client_url": client_url,
                    "account_info": {
                        "uid": uid,
                        "password": password,
                        "message": "Token generated successfully but could not decode for additional info",
                    },
                    "garena_tokens": {"access_token": access_token_garena, "open_id": td["open_id"]},
                }
            )
        )

    except Exception as e:
        return jsonify(add_signature({"status": "error", "message": str(e)}))


@app.route("/decode_token", methods=["GET"])
def decode_token_endpoint():
    try:
        token = request.args.get("token")
        if not token:
            return jsonify(add_signature({"status": "error", "message": "Token parameter is required"}))

        token_data = decode_jwt(token)
        if not token_data:
            return jsonify(add_signature({"status": "error", "message": "Failed to decode token"}))

        account_id = token_data.get("account_id", "N/A")
        nickname = token_data.get("nickname", "N/A")
        noti_region = token_data.get("noti_region", "N/A")
        lock_region = token_data.get("lock_region", "N/A")
        external_id = token_data.get("external_id", "N/A")
        country_code = token_data.get("country_code", "N/A")
        external_uid = token_data.get("external_uid", "N/A")
        exp_timestamp = token_data.get("exp", "N/A")

        exp_date = "N/A"
        if exp_timestamp != "N/A":
            try:
                exp_date = datetime.fromtimestamp(exp_timestamp).strftime("%Y-%m-%d %H:%M:%S")
            except Exception:
                exp_date = str(exp_timestamp)

        server = get_server_from_region(lock_region or noti_region)

        return jsonify(
            add_signature(
                {
                    "status": "success",
                    "decoded_token": token_data,
                    "account_info": {
                        "account_id": account_id,
                        "nickname": nickname,
                        "server": server,
                        "region": lock_region or noti_region,
                        "country_code": country_code,
                        "external_id": external_id,
                        "external_uid": external_uid,
                        "token_expiry": exp_date,
                    },
                }
            )
        )
    except Exception as e:
        return jsonify(add_signature({"status": "error", "message": str(e)}))


@app.errorhandler(404)
def not_found(error):
    return jsonify(add_signature({"error": "Not Found", "message": "Page not found"})), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify(add_signature({"error": "Internal Server Error", "message": "Internal server error"})), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
