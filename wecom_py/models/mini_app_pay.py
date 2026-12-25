"""企业微信 mini_app_pay 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import ISODateString, JSONObject, RequestFields
from ..core.models import StatusResponse as StatusResponse


class BusinessLicense(RequestFields, total=False):
    """营业执照资料.

    Attributes:
        cert_type: 证件类型。
        business_license_copy_open_wx_pay_media_id: 证件照片素材标识。
        business_license_number: 执照注册号。
        merchant_name: 商户名称。
        legal_person: 法定代表人。
        company_address: 注册地址。
        business_time_begin_time: 营业开始日期。
        business_time_end_time: 营业结束日期。
    """

    cert_type: int
    business_license_copy_open_wx_pay_media_id: str
    business_license_number: str
    merchant_name: str
    legal_person: str
    company_address: str
    business_time_begin_time: str
    business_time_end_time: str


class FinanceInstitution(RequestFields, total=False):
    """金融机构许可资料.

    Attributes:
        finance_type: 机构类型。
        finance_license_pics_open_wx_pay_media_id: 许可证图片素材标识列表。
    """

    finance_type: str
    finance_license_pics_open_wx_pay_media_id: list[str]


class IdentityDocument(RequestFields, total=False):
    """负责人或受益人的证件信息.

    Attributes:
        id_card_copy_open_wx_pay_media_id: 证件正面素材标识。
        id_card_national_open_wx_pay_media_id: 证件反面素材标识。
        id_card_name: 证件姓名。
        id_card_number: 证件号码。
        id_card_address: 证件地址。
        id_card_valid_time_begin: 有效期开始日期。
        id_card_valid_time: 有效期结束日期。
        id_doc_type: 证件类别。
    """

    id_card_copy_open_wx_pay_media_id: str
    id_card_national_open_wx_pay_media_id: str
    id_card_name: str
    id_card_number: str
    id_card_address: str
    id_card_valid_time_begin: str
    id_card_valid_time: str
    id_doc_type: int


class MerchantContact(RequestFields, total=False):
    """商户联系人.

    Attributes:
        contact_type: 联系人类型。
        contact_info: 证件信息。
        business_authorization_letter_open_wx_pay_media_id: 授权函素材标识。
        mobile_phone: 联系电话。
        contact_email: 联系邮箱。
    """

    contact_type: str
    contact_info: IdentityDocument
    business_authorization_letter_open_wx_pay_media_id: str
    mobile_phone: str
    contact_email: str


class BankCertificates(RequestFields, total=False):
    """结算账户的补充证明.

    Attributes:
        settlement_certificate_open_wx_pay_media_id: 结算授权书素材标识。
        relationship_certificate_open_wx_pay_media_id: 关系证明素材标识。
        other_certificate_open_wx_pay_media_id: 其他证明素材标识列表。
    """

    settlement_certificate_open_wx_pay_media_id: str
    relationship_certificate_open_wx_pay_media_id: str
    other_certificate_open_wx_pay_media_id: list[str]


class SettlementAccount(RequestFields, total=False):
    """结算银行账户.

    Attributes:
        bank_account_type: 账户类型。
        account_bank: 开户银行。
        account_name: 账户名称。
        bank_address_code: 开户地行政区划代码。
        bank_name: 开户支行。
        account_number: 结算账号。
        bank_card_supplement: 补充证明。
    """

    bank_account_type: int
    account_bank: str
    account_name: str
    bank_address_code: str
    bank_name: str
    account_number: str
    bank_card_supplement: BankCertificates


class SalesScene(RequestFields, total=False):
    """商户经营场景.

    Attributes:
        type: 场景类型。
        store_url: 线上店铺地址。
        store_pic_open_wx_pay_media_id: 店铺截图素材标识。
        address_code: 门店地区编码。
        offline_address: 门店地址。
        entrance_pic_open_wx_pay_media_id: 门头照片素材标识。
        indoor_pic_open_wx_pay_media_id: 店内照片素材标识。
    """

    type: int
    store_url: str
    store_pic_open_wx_pay_media_id: str
    address_code: str
    offline_address: str
    entrance_pic_open_wx_pay_media_id: str
    indoor_pic_open_wx_pay_media_id: str


class MerchantPictures(RequestFields, total=False):
    """资质与补充材料图片.

    Attributes:
        id: 预先上传的图片素材标识列表。
    """

    id: list[str]


class ApplyMchBody(TypedDict, total=False):
    """提交创建对外收款账户的申请单的 JSON 业务字段.

    Attributes:
        out_request_no: 业务申请编号，长度限制为1~32个字符，必填。
        organization_type: 主体类型，必填。
        business_license_info: 营业执照/登记证书信息，1、主体为“个体/企业”时，请上传营业执照。2、主体为“事业单位/社会团体组织”时，请上传登记证书，必填。
        finance_institution_info: 金融机构许可证信息，当主体是金融机构时必填。
        merchant_short_name: 商户简称，UTF-8格式，中文占3个字节，即最多21个汉字长度。将在支付完成页向买家展示，需与商家的实际售卖商品相符，必填。
        id_card_info: 经营者/法人证件信息，必填。
        owner: 经营者/法人是否为受益人，主体类型为企业时，需要填写：1、若经营者/法人是最终受益人，则填写：true。2、若经营者/法人不是最终受益人，则填写：false。
        ubo_info: 最终受益人信息。
        contact_info: 超级管理员信息，超级管理员需在开户后进行签约，并可接收日常重要管理信息和进行资金操作，请确定其为商户法定代表人或负责人，必填。
        account_info: 结算账户信息，请填写商家提现收款的银行账户信息，必填。
        sales_scene_info: 经营场景证明，必填。
        business_id: 经营范围，不同的主体类型可以选择的经营范围是不同的，必填。
        qualifications: 商户资质材料。
        business_addition_pics: 补充材料，根据实际审核情况，额外要求提供。最多可上传5张照片，请填写通过预先上传图片生成好的图片ID。
        user_id: 成员标识，协议字段 userid，必填。
    """

    out_request_no: Required[Annotated[str, Field(max_length=32)]]
    organization_type: Required[int]
    business_license_info: Required[BusinessLicense]
    finance_institution_info: FinanceInstitution
    merchant_short_name: Required[str]
    id_card_info: Required[IdentityDocument]
    owner: bool
    ubo_info: IdentityDocument
    contact_info: Required[MerchantContact]
    account_info: Required[SettlementAccount]
    sales_scene_info: Required[SalesScene]
    business_id: Required[int]
    qualifications: MerchantPictures
    business_addition_pics: MerchantPictures
    user_id: Required[Annotated[str, Field(alias="userid")]]


class ApplyMchResponse(StatusResponse):
    """提交创建对外收款账户的申请单的返回字段.

    Attributes:
        error_description: 返回的具体错误信息。
    """

    error_description: Optional[str] = Field(None, description="返回的具体错误信息")


class CloseOrderBody(TypedDict, total=False):
    """关闭订单的 JSON 业务字段.

    Attributes:
        mch_id: 商户号，协议字段 mchid，必填。
        out_trade_no: 商户系统内的订单号，必填。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid", max_length=32)]]
    out_trade_no: Required[Annotated[str, Field(max_length=32)]]


class OrderAmount(RequestFields):
    """Order Amount 字段.

    Attributes:
        total: 订单总金额，单位为分。
        currency: 交易币种。
    """

    total: int
    currency: Literal["CNY"]


class RefundAmount(OrderAmount):
    """Refund Amount 字段.

    Attributes:
        refund: 申请退款金额，单位为分。
    """

    refund: int


class OrderPayer(RequestFields):
    """Order Payer 字段.

    Attributes:
        openid: 付款人在对应应用下的 OpenID，最短长度 1。
    """

    openid: Annotated[str, Field(min_length=1, max_length=128)]


class StoreInfo(RequestFields, total=False):
    """Store Info 字段.

    Attributes:
        id: 门店编号，最短长度 1，必填。
        name: 门店名称。
        area_code: 门店所属地区编码。
        address: 门店详细地址。
    """

    id: Required[Annotated[str, Field(min_length=1, max_length=32)]]
    name: str
    area_code: str
    address: str


class SceneInfo(RequestFields, total=False):
    """Scene Info 字段.

    Attributes:
        payer_client_ip: 付款人终端的 IP 地址，最短长度 1，必填。
        device_id: 商户终端设备标识。
        store_info: 交易发生的门店信息。
    """

    payer_client_ip: Required[Annotated[str, Field(min_length=1, max_length=45)]]
    device_id: str
    store_info: StoreInfo


class GoodsDetail(RequestFields, total=False):
    """Goods Detail 字段.

    Attributes:
        merchant_goods_id: 商户侧商品编号，必填。
        wechatpay_goods_id: 微信支付侧商品编号。
        goods_name: 商品名称。
        quantity: 交易商品数量，必填。
        unit_price: 商品单价，单位为分，必填。
    """

    merchant_goods_id: Required[str]
    wechatpay_goods_id: str
    goods_name: str
    quantity: Required[int]
    unit_price: Required[int]


class OrderDetail(RequestFields, total=False):
    """Order Detail 字段.

    Attributes:
        cost_price: 订单原价，单位为分。
        invoice_id: 商品小票标识。
        goods_detail: 订单内各项商品的明细。
    """

    cost_price: int
    invoice_id: str
    goods_detail: list[GoodsDetail]


class CreateOrderBody(TypedDict, total=False):
    """小程序下单的 JSON 业务字段.

    Attributes:
        app_id: 支付应用标识，协议字段 appid，必填。
        mch_id: 商户号，协议字段 mchid，必填。
        out_trade_no: 商户系统内的订单号，必填。
        description: 订单商品描述，必填。
        scene_key: 交易场景标识，协议字段 scenekey。
        amount: 交易金额信息，必填。
        payer: 付款人信息，必填。
        time_expire: 订单支付截止时间。
        attach: 商户随订单附带的数据。
        goods_tag: 商品优惠标记。
        scene_info: 交易场景及终端信息。
        detail: 订单优惠明细。
    """

    app_id: Required[Annotated[str, Field(alias="appid", max_length=32)]]
    mch_id: Required[Annotated[str, Field(alias="mchid", max_length=32)]]
    out_trade_no: Required[Annotated[str, Field(max_length=32)]]
    description: Required[Annotated[str, Field(max_length=127)]]
    scene_key: Annotated[str, Field(alias="scenekey", max_length=256)]
    amount: Required[OrderAmount]
    payer: Required[OrderPayer]
    time_expire: Annotated[str, Field(max_length=64)]
    attach: Annotated[str, Field(max_length=128)]
    goods_tag: Annotated[str, Field(max_length=32)]
    scene_info: SceneInfo
    detail: OrderDetail


class CreateOrderResponse(StatusResponse):
    """小程序下单的返回字段.

    Attributes:
        prepay_id: 预支付交易会话标识。
    """

    prepay_id: Optional[str] = Field(None, description="预支付交易会话标识")


class GetApplymentStatusBody(TypedDict, total=False):
    """查询申请单状态的 JSON 业务字段.

    Attributes:
        out_request_no: 业务申请编号，长度限制为1~32个字符，在中提交，必填。
    """

    out_request_no: Required[Annotated[str, Field(max_length=32)]]


class GetApplymentStatusResponse(StatusResponse):
    """查询申请单状态的返回字段.

    Attributes:
        status: 申请单的具体状态，参考申请单状态参数说明。
        apply_state: 申请单当前所处阶段，对应关系参考申请阶段对应关系。
        real_sign_state: 当前签约阶段，对应关系参考签约阶段对应关系。
        reject_reason: 驳回理由。
    """

    status: Optional[JSONObject] = Field(
        None, description="申请单的具体状态，参考申请单状态参数说明"
    )
    apply_state: Optional[StrictInt] = Field(
        None, description="申请单当前所处阶段，对应关系参考申请阶段对应关系"
    )
    real_sign_state: Optional[StrictInt] = Field(
        None, description="当前签约阶段，对应关系参考签约阶段对应关系"
    )
    reject_reason: Optional[str] = Field(None, description="驳回理由")


class GetBillBody(TypedDict, total=False):
    """交易账单申请的 JSON 业务字段.

    Attributes:
        bill_date: 账单所属日期，必填。
        mch_id: 商户号，协议字段 mchid，必填。
        bill_type: 需要下载的账单类型。
        tar_type: 账单文件压缩格式。
    """

    bill_date: Required[ISODateString]
    mch_id: Required[Annotated[str, Field(alias="mchid", max_length=32)]]
    bill_type: Literal["ALL", "SUCCESS", "REFUND"]
    tar_type: Literal["GZIP"]


class GetBillResponse(StatusResponse):
    """交易账单申请的返回字段.

    Attributes:
        download_url: 供下一步请求账单文件的下载地址，该地址30s内有效。
        hash_type: 枚举值：。
        hash_value: 原始账单（gzip需要解压缩）的摘要值，用于校验文件的完整性。
        auth: https请求校验头，用于作为https校验的Authorization。
    """

    download_url: Optional[str] = Field(
        None, description="供下一步请求账单文件的下载地址，该地址30s内有效"
    )
    hash_type: Optional[str] = Field(None, description="枚举值：")
    hash_value: Optional[str] = Field(
        None, description="原始账单（gzip需要解压缩）的摘要值，用于校验文件的完整性"
    )
    auth: Optional[str] = Field(
        None, description="https请求校验头，用于作为https校验的Authorization"
    )


class GetOrderBody(TypedDict, total=False):
    """查询订单的 JSON 业务字段.

    Attributes:
        mch_id: 商户号，协议字段 mchid，必填。
        out_trade_no: 商户系统内的订单号，必填。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid", max_length=32)]]
    out_trade_no: Required[Annotated[str, Field(max_length=32)]]


class GetOrderResponse(StatusResponse):
    """查询订单的返回字段.

    Attributes:
        mch_id: 二级商户号，由企业微信生成并下发，协议字段 mchid。
        out_trade_no: 商户系统内部订单号，只能是数字、大小 写字母_-*且在同一个商户号下唯一。
        trade_state: 交易状态，枚举值：。
        trade_state_desc: 示例值：支付失败，请重新下单支付。
        payer: 付款人信息。
        transaction_id: 微信支付系统生成的订单号。
    """

    mch_id: Optional[str] = Field(
        None, alias="mchid", description="二级商户号，由企业微信生成并下发"
    )
    out_trade_no: Optional[str] = Field(
        None,
        description="商户系统内部订单号，只能是数字、大小 写字母_-*且在同一个商户号下唯一",
    )
    trade_state: Optional[str] = Field(None, description="交易状态，枚举值：")
    trade_state_desc: Optional[str] = Field(
        None, description="示例值：支付失败，请重新下单支付"
    )
    payer: Optional[JSONObject] = Field(None, description="payer")
    transaction_id: Optional[str] = Field(None, description="微信支付系统生成的订单号")


class GetRefundDetailBody(TypedDict, total=False):
    """查询退款的 JSON 业务字段.

    Attributes:
        mch_id: 商户号，协议字段 mchid，必填。
        out_refund_no: 商户系统内的退款单号，最短长度 1，必填。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid", max_length=32)]]
    out_refund_no: Required[Annotated[str, Field(min_length=1, max_length=64)]]


class GetRefundDetailResponse(StatusResponse):
    """查询退款的返回字段.

    Attributes:
        out_refund_no: 商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔。
        out_trade_no: 返回的原交易订单号。
        channel: ORIGINAL：原路退款。
        user_received_account: 取当前退款单的退款入账方。
        success_time: 退款成功时间，退款状态status为SUCCESS（退款成功）时，返回该字段。
        create_time: 退款申请创建时间。
        status: 退款状态，枚举值：。
        amount: 订单退款金额信息，详见Amount。
    """

    out_refund_no: Optional[str] = Field(
        None,
        description="商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔",
    )
    out_trade_no: Optional[str] = Field(None, description="返回的原交易订单号")
    channel: Optional[str] = Field(None, description="ORIGINAL：原路退款")
    user_received_account: Optional[str] = Field(
        None, description="取当前退款单的退款入账方"
    )
    success_time: Optional[str] = Field(
        None,
        description="退款成功时间，退款状态status为SUCCESS（退款成功）时，返回该字段",
    )
    create_time: Optional[str] = Field(None, description="create_time")
    status: Optional[str] = Field(None, description="退款状态，枚举值：")
    amount: Optional[JSONObject] = Field(
        None, description="订单退款金额信息，详见Amount"
    )


class GetSignBody(TypedDict, total=False):
    """获取支付签名的 JSON 业务字段.

    Attributes:
        app_id: 支付应用标识，协议字段 appid，必填。
        prepay_id: 预支付交易会话标识，最短长度 1，必填。
        sign_type: 支付签名算法类型。
        nonce: 支付请求随机串，必填。
        timestamp: 支付请求时间戳，必填。
    """

    app_id: Required[Annotated[str, Field(alias="appid", max_length=32)]]
    prepay_id: Required[Annotated[str, Field(min_length=1, max_length=128)]]
    sign_type: Literal["RSA"]
    nonce: Required[Annotated[str, Field(pattern="^[0-9A-Za-z]{1,32}$")]]
    timestamp: Required[int]


class GetSignResponse(StatusResponse):
    """获取支付签名的返回字段.

    Attributes:
        pay_sign: 签名，使用字段appid、timestamp、nonce、prepay_id计算得出的签名值。
    """

    pay_sign: Optional[str] = Field(
        None,
        description="签名，使用字段appid、timestamp、nonce、prepay_id计算得出的签名值",
    )


class RefundBody(TypedDict, total=False):
    """申请退款的 JSON 业务字段.

    Attributes:
        mch_id: 商户号，协议字段 mchid，必填。
        app_id: 支付应用标识，协议字段 appid，必填。
        out_trade_no: 商户系统内的订单号，必填。
        out_refund_no: 商户系统内的退款单号，最短长度 1，必填。
        reason: 申请退款的原因。
        funds_account: 退款资金来源账户。
        amount: 交易金额信息，必填。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid", max_length=32)]]
    app_id: Required[Annotated[str, Field(alias="appid", max_length=32)]]
    out_trade_no: Required[Annotated[str, Field(max_length=32)]]
    out_refund_no: Required[Annotated[str, Field(min_length=1, max_length=64)]]
    reason: Annotated[str, Field(max_length=80)]
    funds_account: Literal["AVAILABLE"]
    amount: Required[RefundAmount]


class RefundResponse(StatusResponse):
    """申请退款的返回字段.

    Attributes:
        out_refund_no: 商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔。
        amount: 订单金额信息，详见Amount。
    """

    out_refund_no: Optional[str] = Field(
        None,
        description="商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔",
    )
    amount: Optional[JSONObject] = Field(None, description="订单金额信息，详见Amount")


class UploadImageResponse(StatusResponse):
    """提交图片的返回字段.

    Attributes:
        open_wx_pay_media_id: 上传后得到的图片id，30天后过期。
    """

    open_wx_pay_media_id: Optional[str] = Field(
        None, description="上传后得到的图片id，30天后过期"
    )
