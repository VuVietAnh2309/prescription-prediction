from flask import Flask, request, jsonify
from flasgger import Swagger
from db.connection import get_db
import json
from flask import Response


app = Flask(__name__)
swagger = Swagger(app)

db = get_db()
collection = db['Medicine']


# record = collection.find_one({}, {"TOATHUOCCHIDINH": 1, "_id": 0})
# print(record)

@app.route('/truyvan', methods=['POST'])
def hoidap():
    """
    Truy vấn thuốc theo thông tin bệnh nhân
    ---
    tags:
      - API Test
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            TENTINHTHANH:
              type: string
              example: "Hồ Chí Minh"
            GIOITINH:
              type: string
              example: "Nữ"
            TUOI:
              type: integer
              example: 75
            MAICD:
              type: string
              example: "I10"
    responses:
      200:
        description: Kết quả truy vấn
        schema:
          type: object
          properties:
            total_benh_nhan:
              type: integer
            thong_ke:
              type: object
              properties:
                nam:
                  type: integer
                nu:
                  type: integer
            danh_sach:
              type: array
              items:
                type: object
    """
    data = request.json
    tinhthanh = data.get("TENTINHTHANH")
    gioi_tinh = data.get("GIOITINH")
    tuoi = data.get("TUOI")
    maicd = data.get("MAICD")

    query = {}
    if tinhthanh:
        query["TENTINHTHANH"] = tinhthanh
    if gioi_tinh:
        query["GIOITINH"] = gioi_tinh
    if tuoi:
        query["TUOI"] = tuoi
    if maicd:
        query["MAICD"] = maicd

    results = list(collection.find(query, {"_id": 0}))

    if not results:
        return jsonify({"response": "Không tìm thấy bệnh nhân nào phù hợp."})

    # Thống kê số lượng nam/nữ
    total_nam = sum(1 for r in results if r.get("GIOITINH") == "Nam")
    total_nu = sum(1 for r in results if r.get("GIOITINH") == "Nữ")

    response_data = {
        "total_benh_nhan": len(results),
        "thong_ke": {
            "nam": total_nam,
            "nu": total_nu
        },
        "danh_sach": []
    }

    for record in results:
        response_data["danh_sach"].append({
            "IDOTAHUOC": record.get("IDOTAHUOC", "N/A"),
            "TENTINHTHANH": record.get("TENTINHTHANH", "N/A"),
            "GIOITINH": record.get("GIOITINH", "N/A"),
            "TUOI": record.get("TUOI", "N/A"),
            "MAICD": record.get("MAICD", "N/A"),
            "TOATHUOCCHIDINH": record.get("TOATHUOCCHIDINH", [])
        })

    return jsonify(response_data)



@app.route('/test', methods=['GET'])
def test_api():
    """
    API kiểm tra thuốc
    ---
    tags:
      - API Test
    responses:
      200:
        description: Danh sách thuốc mẫu
        schema:
          type: object
          properties:
            TOATHUOCCHIDINH:
              type: array
              items:
                type: string
    """
    data = {
        "TOATHUOCCHIDINH": [
            "Lacisartan HCT 100/12.5 - Hàm lượng: 100mg + 12,5mg - Dạng: Viên - Số lượng yêu cầu: 28.0",
            "Amdepin Duo - Hàm lượng: 5mg + 10mg - Dạng: Viên - Số lượng yêu cầu: 28.0"
        ]
    }
    return app.response_class(
        response=json.dumps(data, ensure_ascii=False),
        status=200,
        mimetype="application/json"
    )


if __name__ == '__main__':
    app.run(debug=True)



#http://127.0.0.1:5000/apidocs/
