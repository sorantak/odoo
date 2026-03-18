# Sale Custom 모듈

판매 주문(Sales Order) 폼에 **Create PO** 버튼을 추가하여, 동일한 제품과 수량으로 구매 주문(Purchase Order)을 수동으로 생성할 수 있는 커스텀 Odoo 모듈입니다.

## 기능

### 핵심 기능: Create PO 버튼
판매 주문 폼 헤더에 "Create PO" 버튼이 추가됩니다. 클릭 시:
- 판매 주문의 모든 제품과 수량을 포함한 구매 주문을 생성합니다
- 구매 주문의 단가는 0으로 설정됩니다 (판매가와 구매가는 별개이므로)
- 생성된 구매 주문 폼으로 자동 이동합니다
- 이미 연결된 구매 주문이 존재하는 경우, 중복 생성 없이 기존 구매 주문으로 이동합니다

### 보너스 기능: 스마트 버튼
- **판매 주문 → 구매 주문**: PO 생성 후 판매 주문 폼 우측 상단에 스마트 버튼이 나타나며, 클릭 시 연결된 구매 주문으로 이동합니다
- **구매 주문 → 판매 주문**: 구매 주문 폼 우측 상단에 스마트 버튼이 나타나며, 클릭 시 원본 판매 주문으로 이동합니다

## 구현 상세

### 모듈 구조
```
sale_custom/
├── __manifest__.py
├── __init__.py
├── models/
│   ├── __init__.py
│   ├── sale_order.py       # Create PO 로직 + purchase_order_id 필드
│   └── purchase_order.py   # sale_order_id 필드 + SO 이동 메서드
└── views/
    ├── sale_order_views.xml      # Create PO 버튼 + PO 스마트 버튼
    └── purchase_order_views.xml  # SO 스마트 버튼
```

### 설계 결정 사항

**`origin` 문자열 대신 Many2one 필드 사용**

SO와 PO의 연결은 기존 `origin` 텍스트 필드 대신 `Many2one` 필드(`purchase_order_id` / `sale_order_id`)로 관리합니다. 이 방식의 장점:
- ID 기반 참조로 문서 이름이 변경되어도 연결이 유지됨
- 스마트 버튼의 `res_id`를 추가 쿼리 없이 바로 사용 가능
- Odoo의 표준 관계형 데이터 모델링 방식과 일치

**멱등성(Idempotent) 버튼 동작**

Create PO 버튼은 클릭 전 기존 연결된 PO 존재 여부를 확인합니다. 버튼을 여러 번 클릭해도 중복 구매 주문이 생성되지 않습니다.

## 설치

```bash
./odoo-bin -d <데이터베이스명> -i sale_custom
```

> **의존 모듈**: `sale`, `purchase`

## 사용 방법

1. 판매 주문을 열거나 새로 생성합니다
2. 제품과 수량을 추가합니다
3. 헤더의 **Create PO** 버튼을 클릭합니다
4. 구매 주문이 자동으로 생성되고 해당 폼으로 이동합니다
5. 각 문서의 스마트 버튼으로 SO ↔ PO 간 자유롭게 이동할 수 있습니다
