#  Zenlayer.com Inc.
#  Copyright (c) 2014-2024 All Rights Reserved.
from zenlayercloud.common.abstract_model import AbstractModel
import warnings

class DescribeDatacentersRequest(AbstractModel):
    def __init__(self):
        self.dcIds = None
        self.isPortAvailable = None

    def _deserialize(self, params):
        self.dcIds = params.get("dcIds")
        self.isPortAvailable = params.get("isPortAvailable")


class DescribeDatacentersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dcSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dcSet") is not None:
            self.dcSet = []
            for item in params.get("dcSet"):
                obj = DataCenterAssemble(item)
                self.dcSet.append(obj)


class DataCenterAssemble(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dcId = None
        self.dcName = None
        self.dcAddress = None
        self.cityName = None
        self.countryName = None
        self.areaName = None
        self.latitude = None
        self.longitude = None
        self.isPortAvailable = None
        self.availableBandwidth = None
        self.regionId = None
        self.dcType = None
        self.partner = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.dcName = params.get("dcName")
        self.dcAddress = params.get("dcAddress")
        self.cityName = params.get("cityName")
        self.countryName = params.get("countryName")
        self.areaName = params.get("areaName")
        self.latitude = params.get("latitude")
        self.longitude = params.get("longitude")
        self.isPortAvailable = params.get("isPortAvailable")
        self.availableBandwidth = params.get("availableBandwidth")
        self.regionId = params.get("regionId")
        self.dcType = params.get("dcType")
        self.partner = params.get("partner")


class DescribeVirtualEdgeDatacentersRequest(AbstractModel):
    def __init__(self):
        self.primaryDcId = None

    def _deserialize(self, params):
        self.primaryDcId = params.get("primaryDcId")


class DescribeVirtualEdgeDatacentersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dcSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dcSet") is not None:
            self.dcSet = []
            for item in params.get("dcSet"):
                obj = DataCenterAssemble(item)
                self.dcSet.append(obj)


class DescribeBorderGatewayDatacentersRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.regionId = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.regionId = params.get("regionId")


class DescribeBorderGatewayDatacentersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dcSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dcSet") is not None:
            self.dcSet = []
            for item in params.get("dcSet"):
                obj = DataCenterAssemble(item)
                self.dcSet.append(obj)


class DescribeVPCDatacentersRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.regionId = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.regionId = params.get("regionId")


class DescribeVPCDatacentersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dcSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dcSet") is not None:
            self.dcSet = []
            for item in params.get("dcSet"):
                obj = DataCenterAssemble(item)
                self.dcSet.append(obj)


class DescribeDatacentersWithServiceRequest(AbstractModel):
    def __init__(self):
        self.cloudRegionId = None
        self.dcId = None
        self.serviceType = None

    def _deserialize(self, params):
        self.cloudRegionId = params.get("cloudRegionId")
        self.dcId = params.get("dcId")
        self.serviceType = params.get("serviceType")


class DescribeDatacentersWithServiceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dcSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dcSet") is not None:
            self.dcSet = []
            for item in params.get("dcSet"):
                obj = DataCenterWithServiceResponse(item)
                self.dcSet.append(obj)


class DataCenterWithServiceResponse(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dcId = None
        self.dcName = None
        self.dcAddress = None
        self.cityName = None
        self.countryName = None
        self.areaName = None
        self.latitude = None
        self.longitude = None
        self.cloudRegionId = None
        self.serviceTypes = None
        self.dcType = None
        self.partner = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.dcName = params.get("dcName")
        self.dcAddress = params.get("dcAddress")
        self.cityName = params.get("cityName")
        self.countryName = params.get("countryName")
        self.areaName = params.get("areaName")
        self.latitude = params.get("latitude")
        self.longitude = params.get("longitude")
        self.cloudRegionId = params.get("cloudRegionId")
        self.serviceTypes = params.get("serviceTypes")
        self.dcType = params.get("dcType")
        self.partner = params.get("partner")


class QueryCloudOnrampPriceRequest(AbstractModel):
    def __init__(self):
        self.cloudType = None
        self.dcId = None
        self.bandwidthMbps = None
        self.vlanId = None
        self.cloudRegionId = None

    def _deserialize(self, params):
        self.cloudType = params.get("cloudType")
        self.dcId = params.get("dcId")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.vlanId = params.get("vlanId")
        self.cloudRegionId = params.get("cloudRegionId")


class QueryCloudOnrampPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class PriceItem(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.discount = None
        self.discountPrice = None
        self.originalPrice = None
        self.unitPrice = None
        self.discountUnitPrice = None
        self.chargeUnit = None
        self.stepPrices = None
        self.amountUnit = None
        self.excessUnitPrice = None
        self.excessDiscountUnitPrice = None
        self.excessAmountUnit = None
        self.category = None

    def _deserialize(self, params):
        self.discount = params.get("discount")
        self.discountPrice = params.get("discountPrice")
        self.originalPrice = params.get("originalPrice")
        self.unitPrice = params.get("unitPrice")
        self.discountUnitPrice = params.get("discountUnitPrice")
        self.chargeUnit = params.get("chargeUnit")
        if params.get("stepPrices") is not None:
            self.stepPrices = []
            for item in params.get("stepPrices"):
                obj = StepPrice(item)
                self.stepPrices.append(obj)
        self.amountUnit = params.get("amountUnit")
        self.excessUnitPrice = params.get("excessUnitPrice")
        self.excessDiscountUnitPrice = params.get("excessDiscountUnitPrice")
        self.excessAmountUnit = params.get("excessAmountUnit")
        self.category = params.get("category")


class StepPrice(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.stepStart = None
        self.stepEnd = None
        self.unitPrice = None
        self.discountUnitPrice = None

    def _deserialize(self, params):
        self.stepStart = params.get("stepStart")
        self.stepEnd = params.get("stepEnd")
        self.unitPrice = params.get("unitPrice")
        self.discountUnitPrice = params.get("discountUnitPrice")


class QueryDataCenterPortPriceRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.portType = None
        self.buildCrossConnectWithAssisted = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.portType = params.get("portType")
        self.buildCrossConnectWithAssisted = params.get("buildCrossConnectWithAssisted")


class QueryDataCenterPortPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.crossConnectPrice = None
        self.crossConnectOneTimeConstructionPrice = None
        self.dcId = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("crossConnectPrice") is not None:
            self.crossConnectPrice = PriceItem(params.get("crossConnectPrice"))
        if params.get("crossConnectOneTimeConstructionPrice") is not None:
            self.crossConnectOneTimeConstructionPrice = PriceItem(params.get("crossConnectOneTimeConstructionPrice"))
        self.dcId = params.get("dcId")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class QueryDataCenterPortPricesRequest(AbstractModel):
    def __init__(self):
        self.dcIds = None
        self.portType = None
        self.buildCrossConnectWithAssisted = None

    def _deserialize(self, params):
        self.dcIds = params.get("dcIds")
        self.portType = params.get("portType")
        self.buildCrossConnectWithAssisted = params.get("buildCrossConnectWithAssisted")


class QueryDataCenterPortPricesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.prices = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("prices") is not None:
            self.prices = []
            for item in params.get("prices"):
                obj = DatacenterPortPrice(item)
                self.prices.append(obj)


class DatacenterPortPrice(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.crossConnectPrice = None
        self.crossConnectOneTimeConstructionPrice = None
        self.dcId = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        if params.get("crossConnectPrice") is not None:
            self.crossConnectPrice = PriceItem(params.get("crossConnectPrice"))
        if params.get("crossConnectOneTimeConstructionPrice") is not None:
            self.crossConnectOneTimeConstructionPrice = PriceItem(params.get("crossConnectOneTimeConstructionPrice"))
        self.dcId = params.get("dcId")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class QueryPrivateConnectPriceRequest(AbstractModel):
    def __init__(self):
        self.internetType = None
        self.bandwidthMbps = None
        self.endpointA = None
        self.endpointZ = None

    def _deserialize(self, params):
        self.internetType = params.get("internetType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        if params.get("endpointA") is not None:
            self.endpointA = PrivateConnectEndpointInfo(params.get("endpointA"))
        if params.get("endpointZ") is not None:
            self.endpointZ = PrivateConnectEndpointInfo(params.get("endpointZ"))


class PrivateConnectEndpointInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dcId = None
        self.cloudType = None
        self.bandwidthMbps = None
        self.vlanId = None
        self.cloudRegionId = None
        self.portType = None
        self.buildCrossConnectWithAssisted = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.cloudType = params.get("cloudType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.vlanId = params.get("vlanId")
        self.cloudRegionId = params.get("cloudRegionId")
        self.portType = params.get("portType")
        self.buildCrossConnectWithAssisted = params.get("buildCrossConnectWithAssisted")


class QueryPrivateConnectPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.endpointAPrice = None
        self.endpointZPrice = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("endpointAPrice") is not None:
            self.endpointAPrice = PrivateConnectEndpointPrice(params.get("endpointAPrice"))
        if params.get("endpointZPrice") is not None:
            self.endpointZPrice = PrivateConnectEndpointPrice(params.get("endpointZPrice"))
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class PrivateConnectEndpointPrice(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.crossConnectPrice = None
        self.crossConnectOneTimeConstructionPrice = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        if params.get("crossConnectPrice") is not None:
            self.crossConnectPrice = PriceItem(params.get("crossConnectPrice"))
        if params.get("crossConnectOneTimeConstructionPrice") is not None:
            self.crossConnectOneTimeConstructionPrice = PriceItem(params.get("crossConnectOneTimeConstructionPrice"))
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class QueryPrivateConnectBandwidthPriceRequest(AbstractModel):
    def __init__(self):
        self.sourceDcId = None
        self.destinationDcId = None
        self.internetType = None
        self.bandwidthMbps = None
        self.serviceLevel = None

    def _deserialize(self, params):
        self.sourceDcId = params.get("sourceDcId")
        self.destinationDcId = params.get("destinationDcId")
        self.internetType = params.get("internetType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.serviceLevel = params.get("serviceLevel")


class QueryPrivateConnectBandwidthPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class QueryCloudRouterBandwidthPriceRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.bandwidthMbps = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.bandwidthMbps = params.get("bandwidthMbps")


class QueryCloudRouterBandwidthPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.price = None
        self.stock = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.stock = params.get("stock")


class CreatePortRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.portName = None
        self.portRemarks = None
        self.portType = None
        self.businessEntityName = None
        self.marketingOptions = None
        self.tags = None
        self.lagName = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.portName = params.get("portName")
        self.portRemarks = params.get("portRemarks")
        self.portType = params.get("portType")
        self.businessEntityName = params.get("businessEntityName")
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))
        if params.get("tags") is not None:
            self.tags = TagAssociation(params.get("tags"))
        self.lagName = params.get("lagName")


class MarketingInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.discountCode = None
        self.usePocVoucher = None

    def _deserialize(self, params):
        self.discountCode = params.get("discountCode")
        self.usePocVoucher = params.get("usePocVoucher")


class TagAssociation(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.tags = None

    def _deserialize(self, params):
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)


class Tag(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.key = None
        self.value = None

    def _deserialize(self, params):
        self.key = params.get("key")
        self.value = params.get("value")


class CreatePortResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.orderNumber = None
        self.portId = None
        self.lagId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.orderNumber = params.get("orderNumber")
        self.portId = params.get("portId")
        self.lagId = params.get("lagId")


class DestroyPortRequest(AbstractModel):
    def __init__(self):
        self.portId = None

    def _deserialize(self, params):
        self.portId = params.get("portId")


class DestroyPortResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class TerminatePortRequest(AbstractModel):
    def __init__(self):
        self.portId = None

    def _deserialize(self, params):
        self.portId = params.get("portId")


class TerminatePortResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class RenewPortRequest(AbstractModel):
    def __init__(self):
        self.portId = None

    def _deserialize(self, params):
        self.portId = params.get("portId")


class RenewPortResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class ModifyPortAttributeRequest(AbstractModel):
    def __init__(self):
        self.portId = None
        self.portName = None
        self.portRemarks = None
        self.businessEntityName = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.portName = params.get("portName")
        self.portRemarks = params.get("portRemarks")
        self.businessEntityName = params.get("businessEntityName")


class ModifyPortAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribePortsRequest(AbstractModel):
    def __init__(self):
        self.pageSize = None
        self.pageNum = None
        self.portIds = None
        self.portName = None
        self.dcId = None
        self.cityName = None
        self.lagIds = None
        self.resourceGroupId = None
        self.tagKeys = None
        self.tags = None

    def _deserialize(self, params):
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")
        self.portIds = params.get("portIds")
        self.portName = params.get("portName")
        self.dcId = params.get("dcId")
        self.cityName = params.get("cityName")
        self.lagIds = params.get("lagIds")
        self.resourceGroupId = params.get("resourceGroupId")
        self.tagKeys = params.get("tagKeys")
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)


class DescribePortsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = PortInfo(item)
                self.dataSet.append(obj)


class PortInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.portId = None
        self.portName = None
        self.portRemarks = None
        self.portType = None
        self.portMode = None
        self.dcId = None
        self.dcName = None
        self.cityName = None
        self.areaName = None
        self.businessEntityName = None
        self.connectionStatus = None
        self.portStatus = None
        self.loaStatus = None
        self.loaDownloadUrl = None
        self.createdTime = None
        self.expiredTime = None
        self.period = None
        self.isCreateBusinessAllowed = None
        self.tags = None
        self.lag = None
        self.partnerDc = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.portName = params.get("portName")
        self.portRemarks = params.get("portRemarks")
        self.portType = params.get("portType")
        self.portMode = params.get("portMode")
        self.dcId = params.get("dcId")
        self.dcName = params.get("dcName")
        self.cityName = params.get("cityName")
        self.areaName = params.get("areaName")
        self.businessEntityName = params.get("businessEntityName")
        self.connectionStatus = params.get("connectionStatus")
        self.portStatus = params.get("portStatus")
        self.loaStatus = params.get("loaStatus")
        self.loaDownloadUrl = params.get("loaDownloadUrl")
        self.createdTime = params.get("createdTime")
        self.expiredTime = params.get("expiredTime")
        self.period = params.get("period")
        self.isCreateBusinessAllowed = params.get("isCreateBusinessAllowed")
        if params.get("tags") is not None:
            self.tags = Tags(params.get("tags"))
        if params.get("lag") is not None:
            self.lag = LagInfo(params.get("lag"))
        if params.get("partnerDc") is not None:
            self.partnerDc = PartnerDcPortInfo(params.get("partnerDc"))


class Tags(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.tags = None

    def _deserialize(self, params):
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)


class LagInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.lagId = None
        self.lagName = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")
        self.lagName = params.get("lagName")


class PartnerDcPortInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.partner = None
        self.status = None
        self.loaIssuedTime = None
        self.freePeriodEndTime = None
        self.billBeginTime = None
        self.billBeginReason = None

    def _deserialize(self, params):
        self.partner = params.get("partner")
        self.status = params.get("status")
        self.loaIssuedTime = params.get("loaIssuedTime")
        self.freePeriodEndTime = params.get("freePeriodEndTime")
        self.billBeginTime = params.get("billBeginTime")
        self.billBeginReason = params.get("billBeginReason")


class DescribeDataCenterPortPriceRequest(AbstractModel):
    def __init__(self):
        self.dcId = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")


class DescribeDataCenterPortPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.portPriceSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("portPriceSet") is not None:
            self.portPriceSet = []
            for item in params.get("portPriceSet"):
                obj = PortPrice(item)
                self.portPriceSet.append(obj)


class PortPrice(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dcId = None
        self.portType = None
        self.portCategory = None
        self.portPrice = None
        self.stock = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.portType = params.get("portType")
        self.portCategory = params.get("portCategory")
        if params.get("portPrice") is not None:
            self.portPrice = PriceItem(params.get("portPrice"))
        self.stock = params.get("stock")


class DescribePortTrafficRequest(AbstractModel):
    def __init__(self):
        self.portId = None
        self.startTime = None
        self.endTime = None
        self.period = None
        self.statistic = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.period = params.get("period")
        self.statistic = params.get("statistic")


class DescribePortTrafficResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataList = None
        self.in95 = None
        self.inAvg = None
        self.inMax = None
        self.inMin = None
        self.out95 = None
        self.outAvg = None
        self.outMax = None
        self.outMin = None
        self.unit = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataList") is not None:
            self.dataList = []
            for item in params.get("dataList"):
                obj = TrafficData(item)
                self.dataList.append(obj)
        self.in95 = params.get("in95")
        self.inAvg = params.get("inAvg")
        self.inMax = params.get("inMax")
        self.inMin = params.get("inMin")
        self.out95 = params.get("out95")
        self.outAvg = params.get("outAvg")
        self.outMax = params.get("outMax")
        self.outMin = params.get("outMin")
        self.unit = params.get("unit")


class TrafficData(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.internetRX = None
        self.internetTX = None
        self.time = None

    def _deserialize(self, params):
        self.internetRX = params.get("internetRX")
        self.internetTX = params.get("internetTX")
        self.time = params.get("time")


class DescribePortUsableVlanRequest(AbstractModel):
    def __init__(self):
        self.portId = None
        self.dcId = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.dcId = params.get("dcId")


class DescribePortUsableVlanResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.inuseVlanList = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.inuseVlanList = params.get("inuseVlanList")


class DescribeGoogleVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeGoogleVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeTencentVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeTencentVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeAliCloudVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeAliCloudVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeHuaweiCloudVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeHuaweiCloudVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeAzureVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeAzureVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeOracleVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeOracleVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeBytePlusVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeBytePlusVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class ModifyCloudBandwidthRequest(AbstractModel):
    def __init__(self):
        self.cloudPortId = None
        self.bandwidthMbps = None

    def _deserialize(self, params):
        self.cloudPortId = params.get("cloudPortId")
        self.bandwidthMbps = params.get("bandwidthMbps")


class ModifyCloudBandwidthResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeCloudAvailableBandwidthTiersRequest(AbstractModel):
    def __init__(self):
        self.cloudType = None
        self.cloudRegionId = None
        self.dcId = None
        self.vlanId = None
        self.cloudPortId = None
        self.cloudAccountId = None
        self.zoneColor = None

    def _deserialize(self, params):
        self.cloudType = params.get("cloudType")
        self.cloudRegionId = params.get("cloudRegionId")
        self.dcId = params.get("dcId")
        self.vlanId = params.get("vlanId")
        self.cloudPortId = params.get("cloudPortId")
        self.cloudAccountId = params.get("cloudAccountId")
        self.zoneColor = params.get("zoneColor")


class DescribeCloudAvailableBandwidthTiersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.availableBandwidthTiers = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.availableBandwidthTiers = params.get("availableBandwidthTiers")


class DescribeAWSRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None

    def _deserialize(self, params):
        self.product = params.get("product")


class DescribeAWSRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class CloudRegion(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.cloudRegionId = None
        self.dataCenter = None
        self.products = None
        self.haTypes = None

    def _deserialize(self, params):
        self.cloudRegionId = params.get("cloudRegionId")
        if params.get("dataCenter") is not None:
            self.dataCenter = DatacenterInfo(params.get("dataCenter"))
        self.products = params.get("products")
        if params.get("haTypes") is not None:
            self.haTypes = []
            for item in params.get("haTypes"):
                obj = HaTypeInfo(item)
                self.haTypes.append(obj)


class DatacenterInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dcId = None
        self.dcName = None
        self.dcAddress = None
        self.cityName = None
        self.countryName = None
        self.areaName = None
        self.latitude = None
        self.longitude = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.dcName = params.get("dcName")
        self.dcAddress = params.get("dcAddress")
        self.cityName = params.get("cityName")
        self.countryName = params.get("countryName")
        self.areaName = params.get("areaName")
        self.latitude = params.get("latitude")
        self.longitude = params.get("longitude")


class HaTypeInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.haType = None
        self.isUsed = None

    def _deserialize(self, params):
        self.haType = params.get("haType")
        self.isUsed = params.get("isUsed")


class DescribeTencentRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None

    def _deserialize(self, params):
        self.product = params.get("product")


class DescribeTencentRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeGoogleRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.product = params.get("product")
        self.pairingKey = params.get("pairingKey")


class DescribeGoogleRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeAzureRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.product = params.get("product")
        self.pairingKey = params.get("pairingKey")


class DescribeAzureRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeOracleRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None
        self.ocId = None

    def _deserialize(self, params):
        self.product = params.get("product")
        self.ocId = params.get("ocId")


class DescribeOracleRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeAliCloudRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None

    def _deserialize(self, params):
        self.product = params.get("product")


class DescribeAliCloudRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeHuaweiCloudRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None

    def _deserialize(self, params):
        self.product = params.get("product")


class DescribeHuaweiCloudRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeBytePlusRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None

    def _deserialize(self, params):
        self.product = params.get("product")


class DescribeBytePlusRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribeAWSVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeAWSVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeVolcengineVlanUsageRequest(AbstractModel):
    def __init__(self):
        self.dcId = None
        self.pairingKey = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.pairingKey = params.get("pairingKey")


class DescribeVolcengineVlanUsageResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.start = None
        self.end = None
        self.usedVlans = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.start = params.get("start")
        self.end = params.get("end")
        self.usedVlans = params.get("usedVlans")


class DescribeVolcengineRegionsRequest(AbstractModel):
    def __init__(self):
        self.product = None

    def _deserialize(self, params):
        self.product = params.get("product")


class DescribeVolcengineRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRegions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cloudRegions") is not None:
            self.cloudRegions = []
            for item in params.get("cloudRegions"):
                obj = CloudRegion(item)
                self.cloudRegions.append(obj)


class DescribePrivateConnectAvailablePortsRequest(AbstractModel):
    def __init__(self):
        self.portIds = None
        self.dcId = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.portIds = params.get("portIds")
        self.dcId = params.get("dcId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribePrivateConnectAvailablePortsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = PortInfo(item)
                self.dataSet.append(obj)


class DescribePrivateConnectsRequest(AbstractModel):
    def __init__(self):
        self.privateConnectIds = None
        self.privateConnectName = None
        self.connectivityStatus = None
        self.privateConnectStatus = None
        self.endpointTypes = None
        self.resourceGroupId = None
        self.pageSize = None
        self.pageNum = None
        self.tagKeys = None
        self.tags = None

    def _deserialize(self, params):
        self.privateConnectIds = params.get("privateConnectIds")
        self.privateConnectName = params.get("privateConnectName")
        self.connectivityStatus = params.get("connectivityStatus")
        self.privateConnectStatus = params.get("privateConnectStatus")
        self.endpointTypes = params.get("endpointTypes")
        self.resourceGroupId = params.get("resourceGroupId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")
        self.tagKeys = params.get("tagKeys")
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)


class DescribePrivateConnectsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = PrivateConnect(item)
                self.dataSet.append(obj)


class PrivateConnect(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.privateConnectId = None
        self.privateConnectName = None
        self.connectivityStatus = None
        self.privateConnectStatus = None
        self.bandwidthMbps = None
        self.resourceGroupId = None
        self.resourceGroupName = None
        self.createTime = None
        self.expiredTime = None
        self.recycledTime = None
        self.endpointA = None
        self.endpointZ = None
        self.source = None
        self.tags = None

    def _deserialize(self, params):
        self.privateConnectId = params.get("privateConnectId")
        self.privateConnectName = params.get("privateConnectName")
        self.connectivityStatus = params.get("connectivityStatus")
        self.privateConnectStatus = params.get("privateConnectStatus")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.resourceGroupId = params.get("resourceGroupId")
        self.resourceGroupName = params.get("resourceGroupName")
        self.createTime = params.get("createTime")
        self.expiredTime = params.get("expiredTime")
        self.recycledTime = params.get("recycledTime")
        if params.get("endpointA") is not None:
            self.endpointA = PrivateConnectEndpoint(params.get("endpointA"))
        if params.get("endpointZ") is not None:
            self.endpointZ = PrivateConnectEndpoint(params.get("endpointZ"))
        self.source = params.get("source")
        if params.get("tags") is not None:
            self.tags = Tags(params.get("tags"))


class PrivateConnectEndpoint(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.endpointId = None
        self.endpointName = None
        self.endpointType = None
        self.connectivityStatus = None
        self.vlanId = None
        self.dataCenter = None
        self.cloudRegionId = None
        self.cloudAccountId = None
        self.sharedChannelId = None
        self.partnerDcNni = None

    def _deserialize(self, params):
        self.endpointId = params.get("endpointId")
        self.endpointName = params.get("endpointName")
        self.endpointType = params.get("endpointType")
        self.connectivityStatus = params.get("connectivityStatus")
        self.vlanId = params.get("vlanId")
        if params.get("dataCenter") is not None:
            self.dataCenter = DatacenterInfo(params.get("dataCenter"))
        self.cloudRegionId = params.get("cloudRegionId")
        self.cloudAccountId = params.get("cloudAccountId")
        self.sharedChannelId = params.get("sharedChannelId")
        if params.get("partnerDcNni") is not None:
            self.partnerDcNni = PartnerDcNniInfo(params.get("partnerDcNni"))


class PartnerDcNniInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.partner = None
        self.zenDc = None
        self.zenDcName = None
        self.cityName = None
        self.availabilityZone = None
        self.partnerLatency = None
        self.partnerSegmentStatus = None

    def _deserialize(self, params):
        self.partner = params.get("partner")
        self.zenDc = params.get("zenDc")
        self.zenDcName = params.get("zenDcName")
        self.cityName = params.get("cityName")
        self.availabilityZone = params.get("availabilityZone")
        self.partnerLatency = params.get("partnerLatency")
        self.partnerSegmentStatus = params.get("partnerSegmentStatus")


class InquiryCreatePrivateConnectPriceRequest(AbstractModel):
    def __init__(self):
        self.bandwidthMbps = None
        self.internetType = None
        self.commitBandwidth = None
        self.endpointA = None
        self.endpointZ = None

    def _deserialize(self, params):
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.internetType = params.get("internetType")
        self.commitBandwidth = params.get("commitBandwidth")
        if params.get("endpointA") is not None:
            self.endpointA = CreateEndpointParam(params.get("endpointA"))
        if params.get("endpointZ") is not None:
            self.endpointZ = CreateEndpointParam(params.get("endpointZ"))


class CreateEndpointParam(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.portId = None
        self.vlanId = None
        self.cloudRegionId = None
        self.cloudAccountId = None
        self.haType = None
        self.cloudBandwidthMbps = None
        self.dcId = None
        self.cloudType = None
        self.endpointName = None
        self.partnerDcNni = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.vlanId = params.get("vlanId")
        self.cloudRegionId = params.get("cloudRegionId")
        self.cloudAccountId = params.get("cloudAccountId")
        self.haType = params.get("haType")
        self.cloudBandwidthMbps = params.get("cloudBandwidthMbps")
        self.dcId = params.get("dcId")
        self.cloudType = params.get("cloudType")
        self.endpointName = params.get("endpointName")
        if params.get("partnerDcNni") is not None:
            self.partnerDcNni = PartnerDcNni(params.get("partnerDcNni"))


class PartnerDcNni(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.zenDc = None
        self.availabilityZone = None

    def _deserialize(self, params):
        self.zenDc = params.get("zenDc")
        self.availabilityZone = params.get("availabilityZone")


class InquiryCreatePrivateConnectPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.privateConnectPrice = None
        self.privateConnectBandwidth = None
        self.endpointAPrice = None
        self.endpointABandwidth = None
        self.endpointZPrice = None
        self.endpointZBandwidth = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("privateConnectPrice") is not None:
            self.privateConnectPrice = PriceItem(params.get("privateConnectPrice"))
        self.privateConnectBandwidth = params.get("privateConnectBandwidth")
        if params.get("endpointAPrice") is not None:
            self.endpointAPrice = PriceItem(params.get("endpointAPrice"))
        self.endpointABandwidth = params.get("endpointABandwidth")
        if params.get("endpointZPrice") is not None:
            self.endpointZPrice = PriceItem(params.get("endpointZPrice"))
        self.endpointZBandwidth = params.get("endpointZBandwidth")


class CreatePrivateConnectRequest(AbstractModel):
    def __init__(self):
        self.privateConnectName = None
        self.bandwidthMbps = None
        self.resourceGroupId = None
        self.endpointA = None
        self.endpointZ = None
        self.tags = None
        self.marketingOptions = None

    def _deserialize(self, params):
        self.privateConnectName = params.get("privateConnectName")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.resourceGroupId = params.get("resourceGroupId")
        if params.get("endpointA") is not None:
            self.endpointA = CreateEndpointParam(params.get("endpointA"))
        if params.get("endpointZ") is not None:
            self.endpointZ = CreateEndpointParam(params.get("endpointZ"))
        if params.get("tags") is not None:
            self.tags = TagAssociation(params.get("tags"))
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))


class CreatePrivateConnectResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.orderNumber = None
        self.privateConnectId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.orderNumber = params.get("orderNumber")
        self.privateConnectId = params.get("privateConnectId")


class ModifyPrivateConnectsAttributeRequest(AbstractModel):
    def __init__(self):
        self.privateConnectIds = None
        self.privateConnectName = None

    def _deserialize(self, params):
        self.privateConnectIds = params.get("privateConnectIds")
        self.privateConnectName = params.get("privateConnectName")


class ModifyPrivateConnectsAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class ModifyPrivateConnectBandwidthRequest(AbstractModel):
    def __init__(self):
        self.privateConnectId = None
        self.bandwidthMbps = None

    def _deserialize(self, params):
        self.privateConnectId = params.get("privateConnectId")
        self.bandwidthMbps = params.get("bandwidthMbps")


class ModifyPrivateConnectBandwidthResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class RenewPrivateConnectRequest(AbstractModel):
    def __init__(self):
        self.privateConnectId = None

    def _deserialize(self, params):
        self.privateConnectId = params.get("privateConnectId")


class RenewPrivateConnectResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeletePrivateConnectRequest(AbstractModel):
    def __init__(self):
        self.privateConnectId = None

    def _deserialize(self, params):
        self.privateConnectId = params.get("privateConnectId")


class DeletePrivateConnectResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DestroyPrivateConnectRequest(AbstractModel):
    def __init__(self):
        self.privateConnectId = None

    def _deserialize(self, params):
        self.privateConnectId = params.get("privateConnectId")


class DestroyPrivateConnectResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribePrivateConnectTrafficRequest(AbstractModel):
    def __init__(self):
        self.privateConnectId = None
        self.startTime = None
        self.endTime = None
        self.period = None
        self.statistic = None

    def _deserialize(self, params):
        self.privateConnectId = params.get("privateConnectId")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.period = params.get("period")
        self.statistic = params.get("statistic")


class DescribePrivateConnectTrafficResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataList = None
        self.in95 = None
        self.inAvg = None
        self.inMax = None
        self.inMin = None
        self.out95 = None
        self.outAvg = None
        self.outMax = None
        self.outMin = None
        self.unit = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataList") is not None:
            self.dataList = []
            for item in params.get("dataList"):
                obj = TrafficData(item)
                self.dataList.append(obj)
        self.in95 = params.get("in95")
        self.inAvg = params.get("inAvg")
        self.inMax = params.get("inMax")
        self.inMin = params.get("inMin")
        self.out95 = params.get("out95")
        self.outAvg = params.get("outAvg")
        self.outMax = params.get("outMax")
        self.outMin = params.get("outMin")
        self.unit = params.get("unit")


class DescribePartnerDcNniCandidatesRequest(AbstractModel):
    def __init__(self):
        self.portId = None
        self.peerDcId = None
        self.bandwidth = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.peerDcId = params.get("peerDcId")
        self.bandwidth = params.get("bandwidth")


class DescribePartnerDcNniCandidatesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.featuredCandidates = None
        self.otherCandidates = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("featuredCandidates") is not None:
            self.featuredCandidates = []
            for item in params.get("featuredCandidates"):
                obj = PartnerDcNniCandidate(item)
                self.featuredCandidates.append(obj)
        if params.get("otherCandidates") is not None:
            self.otherCandidates = []
            for item in params.get("otherCandidates"):
                obj = PartnerDcNniCandidate(item)
                self.otherCandidates.append(obj)


class PartnerDcNniCandidate(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.zenDc = None
        self.zenDcName = None
        self.cityName = None
        self.availabilityZone = None
        self.tags = None
        self.availableBandwidth = None
        self.partnerLatency = None
        self.backboneLatency = None
        self.totalLatency = None
        self.privateConnectPrice = None
        self.connectionPrice = None

    def _deserialize(self, params):
        self.zenDc = params.get("zenDc")
        self.zenDcName = params.get("zenDcName")
        self.cityName = params.get("cityName")
        self.availabilityZone = params.get("availabilityZone")
        self.tags = params.get("tags")
        self.availableBandwidth = params.get("availableBandwidth")
        self.partnerLatency = params.get("partnerLatency")
        self.backboneLatency = params.get("backboneLatency")
        self.totalLatency = params.get("totalLatency")
        if params.get("privateConnectPrice") is not None:
            self.privateConnectPrice = PriceItem(params.get("privateConnectPrice"))
        if params.get("connectionPrice") is not None:
            self.connectionPrice = PriceItem(params.get("connectionPrice"))


class DescribeCloudRouterAvailablePortsRequest(AbstractModel):
    def __init__(self):
        self.portIds = None
        self.dcId = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.portIds = params.get("portIds")
        self.dcId = params.get("dcId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeCloudRouterAvailablePortsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = PortInfo(item)
                self.dataSet.append(obj)


class DescribeCloudRouterAvailableVpcsRequest(AbstractModel):
    def __init__(self):
        self.vpcId = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.vpcId = params.get("vpcId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeCloudRouterAvailableVpcsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = CloudRouterAvailableVpc(item)
                self.dataSet.append(obj)


class CloudRouterAvailableVpc(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.vpcId = None
        self.vpcName = None
        self.dataCenter = None
        self.cidrBlock = None

    def _deserialize(self, params):
        self.vpcId = params.get("vpcId")
        self.vpcName = params.get("vpcName")
        if params.get("dataCenter") is not None:
            self.dataCenter = DatacenterInfo(params.get("dataCenter"))
        self.cidrBlock = params.get("cidrBlock")


class CreateCloudRouterRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterName = None
        self.cloudRouterDescription = None
        self.edgePoints = None
        self.resourceGroupId = None
        self.marketingOptions = None
        self.tags = None

    def _deserialize(self, params):
        self.cloudRouterName = params.get("cloudRouterName")
        self.cloudRouterDescription = params.get("cloudRouterDescription")
        if params.get("edgePoints") is not None:
            self.edgePoints = []
            for item in params.get("edgePoints"):
                obj = CreateCloudRouterEdgePoint(item)
                self.edgePoints.append(obj)
        self.resourceGroupId = params.get("resourceGroupId")
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))
        if params.get("tags") is not None:
            self.tags = TagAssociation(params.get("tags"))


class CreateCloudRouterEdgePoint(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.edgePointName = None
        self.vpcId = None
        self.zbgId = None
        self.portId = None
        self.cloudType = None
        self.cloudAccountId = None
        self.dcId = None
        self.cloudRegionId = None
        self.haType = None
        self.vlanId = None
        self.bandwidthMbps = None
        self.cloudBandwidthMbps = None
        self.ipAddress = None
        self.bgpConnection = None
        self.staticRoutes = None
        self.ipSecTunnel = None
        self.customerPublicIP = None
        self.customerPrivateIP = None
        self.virtualEdgePrivateIP = None
        self.psk = None
        self.enableHealthCheck = None
        self.backupIpSec = None
        self.ipSecBgpConnection = None
        self.ipSecStaticRoutes = None
        self.marketingInfo = None

    def _deserialize(self, params):
        self.edgePointName = params.get("edgePointName")
        self.vpcId = params.get("vpcId")
        self.zbgId = params.get("zbgId")
        self.portId = params.get("portId")
        self.cloudType = params.get("cloudType")
        self.cloudAccountId = params.get("cloudAccountId")
        self.dcId = params.get("dcId")
        self.cloudRegionId = params.get("cloudRegionId")
        self.haType = params.get("haType")
        self.vlanId = params.get("vlanId")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.cloudBandwidthMbps = params.get("cloudBandwidthMbps")
        self.ipAddress = params.get("ipAddress")
        if params.get("bgpConnection") is not None:
            self.bgpConnection = BGPConnection(params.get("bgpConnection"))
        if params.get("staticRoutes") is not None:
            self.staticRoutes = []
            for item in params.get("staticRoutes"):
                obj = IPRoute(item)
                self.staticRoutes.append(obj)
        self.ipSecTunnel = params.get("ipSecTunnel")
        self.customerPublicIP = params.get("customerPublicIP")
        self.customerPrivateIP = params.get("customerPrivateIP")
        self.virtualEdgePrivateIP = params.get("virtualEdgePrivateIP")
        self.psk = params.get("psk")
        self.enableHealthCheck = params.get("enableHealthCheck")
        if params.get("backupIpSec") is not None:
            self.backupIpSec = BackupIPSecConfig(params.get("backupIpSec"))
        if params.get("ipSecBgpConnection") is not None:
            self.ipSecBgpConnection = IPSecBGPConnection(params.get("ipSecBgpConnection"))
        if params.get("ipSecStaticRoutes") is not None:
            self.ipSecStaticRoutes = []
            for item in params.get("ipSecStaticRoutes"):
                obj = IPSecStaticRoute(item)
                self.ipSecStaticRoutes.append(obj)
        if params.get("marketingInfo") is not None:
            self.marketingInfo = MarketingInfo(params.get("marketingInfo"))


class BGPConnection(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.peerIpAddress = None
        self.peerAsn = None
        self.password = None
        self.localAsn = None

    def _deserialize(self, params):
        self.peerIpAddress = params.get("peerIpAddress")
        self.peerAsn = params.get("peerAsn")
        self.password = params.get("password")
        self.localAsn = params.get("localAsn")


class IPRoute(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.prefix = None
        self.nextHop = None

    def _deserialize(self, params):
        self.prefix = params.get("prefix")
        self.nextHop = params.get("nextHop")


class BackupIPSecConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dcId = None
        self.password = None
        self.customerPrivateIP = None
        self.virtualEdgePrivateIP = None
        self.psk = None

    def _deserialize(self, params):
        self.dcId = params.get("dcId")
        self.password = params.get("password")
        self.customerPrivateIP = params.get("customerPrivateIP")
        self.virtualEdgePrivateIP = params.get("virtualEdgePrivateIP")
        self.psk = params.get("psk")


class IPSecBGPConnection(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.customerAsn = None
        self.virtualEdgeAsn = None
        self.password = None

    def _deserialize(self, params):
        self.customerAsn = params.get("customerAsn")
        self.virtualEdgeAsn = params.get("virtualEdgeAsn")
        self.password = params.get("password")


class IPSecStaticRoute(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.cidr = None

    def _deserialize(self, params):
        self.cidr = params.get("cidr")


class CreateCloudRouterResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cloudRouterId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.cloudRouterId = params.get("cloudRouterId")


class DescribeCloudRoutersRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterIds = None
        self.cloudRouterName = None
        self.cloudRouterStatus = None
        self.edgePointId = None
        self.resourceGroupId = None
        self.pageSize = None
        self.pageNum = None
        self.tagKeys = None
        self.tags = None

    def _deserialize(self, params):
        self.cloudRouterIds = params.get("cloudRouterIds")
        self.cloudRouterName = params.get("cloudRouterName")
        self.cloudRouterStatus = params.get("cloudRouterStatus")
        self.edgePointId = params.get("edgePointId")
        self.resourceGroupId = params.get("resourceGroupId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")
        self.tagKeys = params.get("tagKeys")
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)


class DescribeCloudRoutersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = CloudRouter(item)
                self.dataSet.append(obj)


class CloudRouter(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.cloudRouterId = None
        self.cloudRouterName = None
        self.cloudRouterDescription = None
        self.createTime = None
        self.expiredTime = None
        self.recycledTime = None
        self.edgePoints = None
        self.cloudRouterStatus = None
        self.connectivityStatus = None
        self.resourceGroupId = None
        self.resourceGroupName = None
        self.period = None
        self.source = None
        self.tags = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")
        self.cloudRouterName = params.get("cloudRouterName")
        self.cloudRouterDescription = params.get("cloudRouterDescription")
        self.createTime = params.get("createTime")
        self.expiredTime = params.get("expiredTime")
        self.recycledTime = params.get("recycledTime")
        if params.get("edgePoints") is not None:
            self.edgePoints = []
            for item in params.get("edgePoints"):
                obj = CloudRouterEdgePoint(item)
                self.edgePoints.append(obj)
        self.cloudRouterStatus = params.get("cloudRouterStatus")
        self.connectivityStatus = params.get("connectivityStatus")
        self.resourceGroupId = params.get("resourceGroupId")
        self.resourceGroupName = params.get("resourceGroupName")
        self.period = params.get("period")
        self.source = params.get("source")
        if params.get("tags") is not None:
            self.tags = Tags(params.get("tags"))


class CloudRouterEdgePoint(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.edgePointId = None
        self.edgePointName = None
        self.connectivityStatus = None
        self.dataCenter = None
        self.edgePointType = None
        self.cloudType = None
        self.cloudAccountId = None
        self.cloudRegionId = None
        self.vpcId = None
        self.zbgId = None
        self.zbgRegionId = None
        self.portId = None
        self.sharedChannelId = None
        self.vlanId = None
        self.bandwidthMbps = None
        self.bgpConnection = None
        self.staticRoutes = None
        self.createTime = None
        self.ipAddress = None

    def _deserialize(self, params):
        self.edgePointId = params.get("edgePointId")
        self.edgePointName = params.get("edgePointName")
        self.connectivityStatus = params.get("connectivityStatus")
        if params.get("dataCenter") is not None:
            self.dataCenter = DatacenterInfo(params.get("dataCenter"))
        self.edgePointType = params.get("edgePointType")
        self.cloudType = params.get("cloudType")
        self.cloudAccountId = params.get("cloudAccountId")
        self.cloudRegionId = params.get("cloudRegionId")
        self.vpcId = params.get("vpcId")
        self.zbgId = params.get("zbgId")
        self.zbgRegionId = params.get("zbgRegionId")
        self.portId = params.get("portId")
        self.sharedChannelId = params.get("sharedChannelId")
        self.vlanId = params.get("vlanId")
        self.bandwidthMbps = params.get("bandwidthMbps")
        if params.get("bgpConnection") is not None:
            self.bgpConnection = BGPConnection(params.get("bgpConnection"))
        if params.get("staticRoutes") is not None:
            self.staticRoutes = []
            for item in params.get("staticRoutes"):
                obj = IPRoute(item)
                self.staticRoutes.append(obj)
        self.createTime = params.get("createTime")
        self.ipAddress = params.get("ipAddress")


class AddCloudRouterEdgePointsRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None
        self.edgePoints = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")
        if params.get("edgePoints") is not None:
            self.edgePoints = []
            for item in params.get("edgePoints"):
                obj = CreateCloudRouterEdgePoint(item)
                self.edgePoints.append(obj)


class AddCloudRouterEdgePointsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.edgePointIds = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.edgePointIds = params.get("edgePointIds")


class ModifyCloudRoutersAttributeRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterIds = None
        self.cloudRouterName = None
        self.cloudRouterDescription = None

    def _deserialize(self, params):
        self.cloudRouterIds = params.get("cloudRouterIds")
        self.cloudRouterName = params.get("cloudRouterName")
        self.cloudRouterDescription = params.get("cloudRouterDescription")


class ModifyCloudRoutersAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeleteCloudRouterEdgePointRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None
        self.edgePointId = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")
        self.edgePointId = params.get("edgePointId")


class DeleteCloudRouterEdgePointResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class ModifyCloudRouterEdgePointBandwidthRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None
        self.edgePointId = None
        self.bandwidthMbps = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")
        self.edgePointId = params.get("edgePointId")
        self.bandwidthMbps = params.get("bandwidthMbps")


class ModifyCloudRouterEdgePointBandwidthResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class ModifyCloudRouterEdgePointRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None
        self.edgePointId = None
        self.bandwidthMbps = None
        self.ipAddress = None
        self.bgpConnection = None
        self.staticRoutes = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")
        self.edgePointId = params.get("edgePointId")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.ipAddress = params.get("ipAddress")
        if params.get("bgpConnection") is not None:
            self.bgpConnection = BGPConnection(params.get("bgpConnection"))
        if params.get("staticRoutes") is not None:
            self.staticRoutes = []
            for item in params.get("staticRoutes"):
                obj = IPRoute(item)
                self.staticRoutes.append(obj)


class ModifyCloudRouterEdgePointResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeleteCloudRouterRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")


class DeleteCloudRouterResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DestroyCloudRouterRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")


class DestroyCloudRouterResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeCloudRouterEdgePointTrafficRequest(AbstractModel):
    def __init__(self):
        self.edgePointId = None
        self.startTime = None
        self.endTime = None
        self.period = None
        self.statistic = None

    def _deserialize(self, params):
        self.edgePointId = params.get("edgePointId")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.period = params.get("period")
        self.statistic = params.get("statistic")


class DescribeCloudRouterEdgePointTrafficResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataList = None
        self.in95 = None
        self.inAvg = None
        self.inMax = None
        self.inMin = None
        self.out95 = None
        self.outAvg = None
        self.outMax = None
        self.outMin = None
        self.unit = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataList") is not None:
            self.dataList = []
            for item in params.get("dataList"):
                obj = TrafficData(item)
                self.dataList.append(obj)
        self.in95 = params.get("in95")
        self.inAvg = params.get("inAvg")
        self.inMax = params.get("inMax")
        self.inMin = params.get("inMin")
        self.out95 = params.get("out95")
        self.outAvg = params.get("outAvg")
        self.outMax = params.get("outMax")
        self.outMin = params.get("outMin")
        self.unit = params.get("unit")


class DescribeCloudRouterDCToDCTrafficRequest(AbstractModel):
    def __init__(self):
        self.cloudRouterId = None
        self.sourceDcId = None
        self.destinationDcId = None
        self.startTime = None
        self.endTime = None
        self.period = None
        self.statistic = None

    def _deserialize(self, params):
        self.cloudRouterId = params.get("cloudRouterId")
        self.sourceDcId = params.get("sourceDcId")
        self.destinationDcId = params.get("destinationDcId")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.period = params.get("period")
        self.statistic = params.get("statistic")


class DescribeCloudRouterDCToDCTrafficResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataList = None
        self.in95 = None
        self.inAvg = None
        self.inMax = None
        self.inMin = None
        self.out95 = None
        self.outAvg = None
        self.outMax = None
        self.outMin = None
        self.unit = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataList") is not None:
            self.dataList = []
            for item in params.get("dataList"):
                obj = TrafficData(item)
                self.dataList.append(obj)
        self.in95 = params.get("in95")
        self.inAvg = params.get("inAvg")
        self.inMax = params.get("inMax")
        self.inMin = params.get("inMin")
        self.out95 = params.get("out95")
        self.outAvg = params.get("outAvg")
        self.outMax = params.get("outMax")
        self.outMin = params.get("outMin")
        self.unit = params.get("unit")


class InquiryCreateInternetPriceRequest(AbstractModel):
    def __init__(self):
        self.peerPortId = None
        self.internetDcId = None
        self.internetType = None
        self.commitBandwidth = None
        self.bandwidth = None
        self.routingType = None
        self.publicIPv4BlockSize = None
        self.bgpRouteType = None
        self.bgpTier = None
        self.ipType = None
        self.publicIpList = None
        self.zbgRegionId = None
        self.haConfig = None
        self.publicInterconnectNetmask = None

    def _deserialize(self, params):
        self.peerPortId = params.get("peerPortId")
        self.internetDcId = params.get("internetDcId")
        self.internetType = params.get("internetType")
        self.commitBandwidth = params.get("commitBandwidth")
        self.bandwidth = params.get("bandwidth")
        self.routingType = params.get("routingType")
        self.publicIPv4BlockSize = params.get("publicIPv4BlockSize")
        self.bgpRouteType = params.get("bgpRouteType")
        self.bgpTier = params.get("bgpTier")
        self.ipType = params.get("ipType")
        if params.get("publicIpList") is not None:
            self.publicIpList = []
            for item in params.get("publicIpList"):
                obj = InternetIpRequest(item)
                self.publicIpList.append(obj)
        self.zbgRegionId = params.get("zbgRegionId")
        if params.get("haConfig") is not None:
            self.haConfig = InternetHaConfig(params.get("haConfig"))
        self.publicInterconnectNetmask = params.get("publicInterconnectNetmask")


class InternetIpRequest(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.netmask = None
        self.ipType = None
        self.ipNetworkType = None
        self.amount = None

    def _deserialize(self, params):
        self.netmask = params.get("netmask")
        self.ipType = params.get("ipType")
        self.ipNetworkType = params.get("ipNetworkType")
        self.amount = params.get("amount")


class InternetHaConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.haMode = None
        self.secondaryPortId = None
        self.secondaryPortVlanId = None

    def _deserialize(self, params):
        self.haMode = params.get("haMode")
        self.secondaryPortId = params.get("secondaryPortId")
        self.secondaryPortVlanId = params.get("secondaryPortVlanId")


class InquiryCreateInternetPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.privateConnectPrice = None
        self.internetBandwidthPrice = None
        self.publicIpPrices = None
        self.publicInterconnectIpPrice = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("privateConnectPrice") is not None:
            self.privateConnectPrice = PriceItem(params.get("privateConnectPrice"))
        if params.get("internetBandwidthPrice") is not None:
            self.internetBandwidthPrice = PriceItem(params.get("internetBandwidthPrice"))
        if params.get("publicIpPrices") is not None:
            self.publicIpPrices = []
            for item in params.get("publicIpPrices"):
                obj = InternetIpPrice(item)
                self.publicIpPrices.append(obj)
        if params.get("publicInterconnectIpPrice") is not None:
            self.publicInterconnectIpPrice = InternetIpPrice(params.get("publicInterconnectIpPrice"))


class InternetIpPrice(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.price = None
        self.netmask = None
        self.qty = None
        self.ipNetworkType = None

    def _deserialize(self, params):
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.netmask = params.get("netmask")
        self.qty = params.get("qty")
        self.ipNetworkType = params.get("ipNetworkType")


class DescribeInternetTrafficRequest(AbstractModel):
    def __init__(self):
        self.internetId = None
        self.startTime = None
        self.endTime = None
        self.period = None
        self.statistic = None

    def _deserialize(self, params):
        self.internetId = params.get("internetId")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.period = params.get("period")
        self.statistic = params.get("statistic")


class DescribeInternetTrafficResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataList = None
        self.in95 = None
        self.inAvg = None
        self.inMax = None
        self.inMin = None
        self.out95 = None
        self.outAvg = None
        self.outMax = None
        self.outMin = None
        self.unit = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataList") is not None:
            self.dataList = []
            for item in params.get("dataList"):
                obj = TrafficData(item)
                self.dataList.append(obj)
        self.in95 = params.get("in95")
        self.inAvg = params.get("inAvg")
        self.inMax = params.get("inMax")
        self.inMin = params.get("inMin")
        self.out95 = params.get("out95")
        self.outAvg = params.get("outAvg")
        self.outMax = params.get("outMax")
        self.outMin = params.get("outMin")
        self.unit = params.get("unit")


class ModifyInternetsAttributeRequest(AbstractModel):
    def __init__(self):
        self.internetIds = None
        self.internetName = None
        self.internetDescription = None

    def _deserialize(self, params):
        self.internetIds = params.get("internetIds")
        self.internetName = params.get("internetName")
        self.internetDescription = params.get("internetDescription")


class ModifyInternetsAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeleteInternetRequest(AbstractModel):
    def __init__(self):
        self.internetId = None

    def _deserialize(self, params):
        self.internetId = params.get("internetId")


class DeleteInternetResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class ModifyInternetConfigRequest(AbstractModel):
    def __init__(self):
        self.internetId = None
        self.type = None
        self.bandwidth = None
        self.commitBandwidth = None
        self.bfd = None
        self.bgp = None
        self.publicIPv4BlockSize = None
        self.ipUuid = None
        self.ipNetworkType = None
        self.marketingInfo = None

    def _deserialize(self, params):
        self.internetId = params.get("internetId")
        self.type = params.get("type")
        self.bandwidth = params.get("bandwidth")
        self.commitBandwidth = params.get("commitBandwidth")
        if params.get("bfd") is not None:
            self.bfd = BFDConfig(params.get("bfd"))
        if params.get("bgp") is not None:
            self.bgp = InternetBgpConfigParam(params.get("bgp"))
        self.publicIPv4BlockSize = params.get("publicIPv4BlockSize")
        self.ipUuid = params.get("ipUuid")
        self.ipNetworkType = params.get("ipNetworkType")
        if params.get("marketingInfo") is not None:
            self.marketingInfo = MarketingInfo(params.get("marketingInfo"))


class BFDConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.bfdTxInterval = None
        self.bfdRxInterval = None
        self.bfdMultiplier = None

    def _deserialize(self, params):
        self.bfdTxInterval = params.get("bfdTxInterval")
        self.bfdRxInterval = params.get("bfdRxInterval")
        self.bfdMultiplier = params.get("bfdMultiplier")


class InternetBgpConfigParam(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.routeType = None
        self.asnList = None
        self.asSetList = None
        self.password = None

    def _deserialize(self, params):
        self.routeType = params.get("routeType")
        self.asnList = params.get("asnList")
        self.asSetList = params.get("asSetList")
        self.password = params.get("password")


class ModifyInternetConfigResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeInternetAvailableAsnsRequest(AbstractModel):
    def __init__(self):
        pass

    def _deserialize(self, params):
        pass


class DescribeInternetAvailableAsnsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = InternetAsnInfo(item)
                self.dataSet.append(obj)


class InternetAsnInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.asn = None
        self.asnType = None

    def _deserialize(self, params):
        self.asn = params.get("asn")
        self.asnType = params.get("asnType")


class DescribeInternetDatacentersRequest(AbstractModel):
    def __init__(self):
        self.peerPortId = None
        self.peerDcId = None
        self.zbgRegionId = None

    def _deserialize(self, params):
        self.peerPortId = params.get("peerPortId")
        self.peerDcId = params.get("peerDcId")
        self.zbgRegionId = params.get("zbgRegionId")


class DescribeInternetDatacentersResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.supportSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("supportSet") is not None:
            self.supportSet = []
            for item in params.get("supportSet"):
                obj = InternetDatacenter(item)
                self.supportSet.append(obj)


class InternetDatacenter(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.dataCenter = None
        self.availableRoutingTypes = None

    def _deserialize(self, params):
        if params.get("dataCenter") is not None:
            self.dataCenter = DatacenterInfo(params.get("dataCenter"))
        if params.get("availableRoutingTypes") is not None:
            self.availableRoutingTypes = []
            for item in params.get("availableRoutingTypes"):
                obj = InternetAvailableRoutingType(item)
                self.availableRoutingTypes.append(obj)


class InternetAvailableRoutingType(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.routingType = None
        self.availableBgpRouteTypes = None
        self.availableBgpTiers = None
        self.peerAsns = None
        self.deliveryType = None
        self.publicInterconnectNetmasks = None

    def _deserialize(self, params):
        self.routingType = params.get("routingType")
        self.availableBgpRouteTypes = params.get("availableBgpRouteTypes")
        self.availableBgpTiers = params.get("availableBgpTiers")
        if params.get("peerAsns") is not None:
            self.peerAsns = []
            for item in params.get("peerAsns"):
                obj = InternetPeerAsn(item)
                self.peerAsns.append(obj)
        self.deliveryType = params.get("deliveryType")
        self.publicInterconnectNetmasks = params.get("publicInterconnectNetmasks")


class InternetPeerAsn(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.tier = None
        self.asn = None

    def _deserialize(self, params):
        self.tier = params.get("tier")
        self.asn = params.get("asn")


class DescribeInternetAvailableCidrBlocksRequest(AbstractModel):
    def __init__(self):
        self.internetDcId = None
        self.routingType = None
        self.zbgRegionId = None
        self.ipUuid = None

    def _deserialize(self, params):
        self.internetDcId = params.get("internetDcId")
        self.routingType = params.get("routingType")
        self.zbgRegionId = params.get("zbgRegionId")
        self.ipUuid = params.get("ipUuid")


class DescribeInternetAvailableCidrBlocksResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.ipv4CidrBlocks = None
        self.ipv6CidrBlocks = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("ipv4CidrBlocks") is not None:
            self.ipv4CidrBlocks = []
            for item in params.get("ipv4CidrBlocks"):
                obj = InternetCidrBlock(item)
                self.ipv4CidrBlocks.append(obj)
        if params.get("ipv6CidrBlocks") is not None:
            self.ipv6CidrBlocks = []
            for item in params.get("ipv6CidrBlocks"):
                obj = InternetCidrBlock(item)
                self.ipv6CidrBlocks.append(obj)


class InternetCidrBlock(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.netmask = None
        self.ipNetworkType = None

    def _deserialize(self, params):
        self.netmask = params.get("netmask")
        self.ipNetworkType = params.get("ipNetworkType")


class InquiryModifyInternetPriceRequest(AbstractModel):
    def __init__(self):
        self.internetId = None
        self.type = None
        self.bandwidth = None
        self.commitBandwidth = None
        self.publicIPv4BlockSize = None
        self.ipUuid = None
        self.ipNetworkType = None
        self.marketingInfo = None

    def _deserialize(self, params):
        self.internetId = params.get("internetId")
        self.type = params.get("type")
        self.bandwidth = params.get("bandwidth")
        self.commitBandwidth = params.get("commitBandwidth")
        self.publicIPv4BlockSize = params.get("publicIPv4BlockSize")
        self.ipUuid = params.get("ipUuid")
        self.ipNetworkType = params.get("ipNetworkType")
        if params.get("marketingInfo") is not None:
            self.marketingInfo = MarketingInfo(params.get("marketingInfo"))


class InquiryModifyInternetPriceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.privateConnectPrice = None
        self.privateConnectBandwidth = None
        self.internetPrice = None
        self.internetIpPrices = None
        self.publicInterconnectIpPrice = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("privateConnectPrice") is not None:
            self.privateConnectPrice = PriceItem(params.get("privateConnectPrice"))
        self.privateConnectBandwidth = params.get("privateConnectBandwidth")
        if params.get("internetPrice") is not None:
            self.internetPrice = PriceItem(params.get("internetPrice"))
        if params.get("internetIpPrices") is not None:
            self.internetIpPrices = []
            for item in params.get("internetIpPrices"):
                obj = InternetIpPriceItem(item)
                self.internetIpPrices.append(obj)
        if params.get("publicInterconnectIpPrice") is not None:
            self.publicInterconnectIpPrice = InternetIpPriceItem(params.get("publicInterconnectIpPrice"))


class InternetIpPriceItem(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.price = None
        self.netmask = None
        self.amount = None
        self.ipNetworkType = None

    def _deserialize(self, params):
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))
        self.netmask = params.get("netmask")
        self.amount = params.get("amount")
        self.ipNetworkType = params.get("ipNetworkType")


class CreateInternetRequest(AbstractModel):
    def __init__(self):
        self.internetName = None
        self.internetDescription = None
        self.peerPortId = None
        self.peerPortVlan = None
        self.internetDcId = None
        self.internetType = None
        self.commitBandwidth = None
        self.bandwidth = None
        self.routingType = None
        self.publicIPv4BlockSize = None
        self.bfd = None
        self.resourceGroupId = None
        self.bgp = None
        self.tags = None
        self.publicIpList = None
        self.zbgRegionId = None
        self.haConfig = None
        self.publicInterconnectNetmask = None

    def _deserialize(self, params):
        self.internetName = params.get("internetName")
        self.internetDescription = params.get("internetDescription")
        self.peerPortId = params.get("peerPortId")
        self.peerPortVlan = params.get("peerPortVlan")
        self.internetDcId = params.get("internetDcId")
        self.internetType = params.get("internetType")
        self.commitBandwidth = params.get("commitBandwidth")
        self.bandwidth = params.get("bandwidth")
        self.routingType = params.get("routingType")
        self.publicIPv4BlockSize = params.get("publicIPv4BlockSize")
        if params.get("bfd") is not None:
            self.bfd = BFDConfig(params.get("bfd"))
        self.resourceGroupId = params.get("resourceGroupId")
        if params.get("bgp") is not None:
            self.bgp = InternetBgpConfig(params.get("bgp"))
        if params.get("tags") is not None:
            self.tags = TagAssociation(params.get("tags"))
        if params.get("publicIpList") is not None:
            self.publicIpList = []
            for item in params.get("publicIpList"):
                obj = InternetIpRequest(item)
                self.publicIpList.append(obj)
        self.zbgRegionId = params.get("zbgRegionId")
        if params.get("haConfig") is not None:
            self.haConfig = InternetHaConfig(params.get("haConfig"))
        self.publicInterconnectNetmask = params.get("publicInterconnectNetmask")


class InternetBgpConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.routeType = None
        self.tier = None
        self.asn = None
        self.password = None
        self.asnList = None
        self.asSetList = None

    def _deserialize(self, params):
        self.routeType = params.get("routeType")
        self.tier = params.get("tier")
        self.asn = params.get("asn")
        self.password = params.get("password")
        self.asnList = params.get("asnList")
        self.asSetList = params.get("asSetList")


class CreateInternetResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.orderNumber = None
        self.internetId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.orderNumber = params.get("orderNumber")
        self.internetId = params.get("internetId")


class DescribeInternetsRequest(AbstractModel):
    def __init__(self):
        self.internetIds = None
        self.internetName = None
        self.resourceGroupId = None
        self.peerPortId = None
        self.internetDcId = None
        self.pageSize = None
        self.pageNum = None
        self.tagKeys = None
        self.tags = None

    def _deserialize(self, params):
        self.internetIds = params.get("internetIds")
        self.internetName = params.get("internetName")
        self.resourceGroupId = params.get("resourceGroupId")
        self.peerPortId = params.get("peerPortId")
        self.internetDcId = params.get("internetDcId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")
        self.tagKeys = params.get("tagKeys")
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)


class DescribeInternetsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = Internet(item)
                self.dataSet.append(obj)


class Internet(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.internetId = None
        self.internetName = None
        self.internetDescription = None
        self.dataCenter = None
        self.peerPortId = None
        self.peerPortName = None
        self.peerDataCenter = None
        self.deliveryType = None
        self.resourceGroupId = None
        self.resourceGroupName = None
        self.createTime = None
        self.routingType = None
        self.internetType = None
        self.bandwidth = None
        self.commitBandwidth = None
        self.bfd = None
        self.bgp = None
        self.interconnect = None
        self.privateConnectId = None
        self.privateConnectName = None
        self.publicIpv4Addresses = None
        self.internetStatus = None
        self.connectivityStatus = None
        self.tags = None
        self.publicIpAddresses = None
        self.haMode = None
        self.zbgRegionId = None
        self.peerPortType = None
        self.haLinks = None

    def _deserialize(self, params):
        self.internetId = params.get("internetId")
        self.internetName = params.get("internetName")
        self.internetDescription = params.get("internetDescription")
        if params.get("dataCenter") is not None:
            self.dataCenter = DatacenterInfo(params.get("dataCenter"))
        self.peerPortId = params.get("peerPortId")
        self.peerPortName = params.get("peerPortName")
        if params.get("peerDataCenter") is not None:
            self.peerDataCenter = DatacenterInfo(params.get("peerDataCenter"))
        self.deliveryType = params.get("deliveryType")
        self.resourceGroupId = params.get("resourceGroupId")
        self.resourceGroupName = params.get("resourceGroupName")
        self.createTime = params.get("createTime")
        self.routingType = params.get("routingType")
        self.internetType = params.get("internetType")
        self.bandwidth = params.get("bandwidth")
        self.commitBandwidth = params.get("commitBandwidth")
        if params.get("bfd") is not None:
            self.bfd = BFDConfig(params.get("bfd"))
        if params.get("bgp") is not None:
            self.bgp = InternetBgpConfig(params.get("bgp"))
        if params.get("interconnect") is not None:
            self.interconnect = InternetInterconnect(params.get("interconnect"))
        self.privateConnectId = params.get("privateConnectId")
        self.privateConnectName = params.get("privateConnectName")
        if params.get("publicIpv4Addresses") is not None:
            self.publicIpv4Addresses = []
            for item in params.get("publicIpv4Addresses"):
                obj = IPAddress(item)
                self.publicIpv4Addresses.append(obj)
        self.internetStatus = params.get("internetStatus")
        self.connectivityStatus = params.get("connectivityStatus")
        if params.get("tags") is not None:
            self.tags = Tags(params.get("tags"))
        if params.get("publicIpAddresses") is not None:
            self.publicIpAddresses = []
            for item in params.get("publicIpAddresses"):
                obj = InternetIpAddress(item)
                self.publicIpAddresses.append(obj)
        self.haMode = params.get("haMode")
        self.zbgRegionId = params.get("zbgRegionId")
        self.peerPortType = params.get("peerPortType")
        if params.get("haLinks") is not None:
            self.haLinks = []
            for item in params.get("haLinks"):
                obj = InternetHaLink(item)
                self.haLinks.append(obj)


class InternetInterconnect(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.vendorIpv4Address = None
        self.customerIpv4Address = None
        self.vendorIpv6Address = None
        self.customerIpv6Address = None

    def _deserialize(self, params):
        self.vendorIpv4Address = params.get("vendorIpv4Address")
        self.customerIpv4Address = params.get("customerIpv4Address")
        self.vendorIpv6Address = params.get("vendorIpv6Address")
        self.customerIpv6Address = params.get("customerIpv6Address")


class IPAddress(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.ipAddress = None
        self.netmask = None
        self.gatewayIpAddress = None

    def _deserialize(self, params):
        self.ipAddress = params.get("ipAddress")
        self.netmask = params.get("netmask")
        self.gatewayIpAddress = params.get("gatewayIpAddress")


class InternetIpAddress(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.ipUuid = None
        self.ipAddress = None
        self.netmask = None
        self.gatewayIpAddress = None
        self.ipType = None
        self.ipNetworkType = None

    def _deserialize(self, params):
        self.ipUuid = params.get("ipUuid")
        self.ipAddress = params.get("ipAddress")
        self.netmask = params.get("netmask")
        self.gatewayIpAddress = params.get("gatewayIpAddress")
        self.ipType = params.get("ipType")
        self.ipNetworkType = params.get("ipNetworkType")


class InternetHaLink(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.isPrimary = None
        self.internetStatus = None
        self.connectivityStatus = None
        self.privateConnectId = None
        self.privateConnectName = None
        self.peerPortId = None
        self.peerPortName = None
        self.peerDataCenter = None
        self.peerPortVlan = None
        self.interconnect = None

    def _deserialize(self, params):
        self.isPrimary = params.get("isPrimary")
        self.internetStatus = params.get("internetStatus")
        self.connectivityStatus = params.get("connectivityStatus")
        self.privateConnectId = params.get("privateConnectId")
        self.privateConnectName = params.get("privateConnectName")
        self.peerPortId = params.get("peerPortId")
        self.peerPortName = params.get("peerPortName")
        if params.get("peerDataCenter") is not None:
            self.peerDataCenter = DatacenterInfo(params.get("peerDataCenter"))
        self.peerPortVlan = params.get("peerPortVlan")
        if params.get("interconnect") is not None:
            self.interconnect = InternetInterconnect(params.get("interconnect"))


class AddLagMemberRequest(AbstractModel):
    def __init__(self):
        self.lagId = None
        self.portId = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")
        self.portId = params.get("portId")


class AddLagMemberResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class RemoveLagMemberRequest(AbstractModel):
    def __init__(self):
        self.lagId = None
        self.portId = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")
        self.portId = params.get("portId")


class RemoveLagMemberResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeleteLagRequest(AbstractModel):
    def __init__(self):
        self.lagId = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")


class DeleteLagResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeLagTrafficRequest(AbstractModel):
    def __init__(self):
        self.lagId = None
        self.startTime = None
        self.endTime = None
        self.period = None
        self.statistic = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.period = params.get("period")
        self.statistic = params.get("statistic")


class DescribeLagTrafficResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataList = None
        self.in95 = None
        self.inAvg = None
        self.inMax = None
        self.inMin = None
        self.out95 = None
        self.outAvg = None
        self.outMax = None
        self.outMin = None
        self.unit = None
        self.memberTrafficRatios = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataList") is not None:
            self.dataList = []
            for item in params.get("dataList"):
                obj = TrafficData(item)
                self.dataList.append(obj)
        self.in95 = params.get("in95")
        self.inAvg = params.get("inAvg")
        self.inMax = params.get("inMax")
        self.inMin = params.get("inMin")
        self.out95 = params.get("out95")
        self.outAvg = params.get("outAvg")
        self.outMax = params.get("outMax")
        self.outMin = params.get("outMin")
        self.unit = params.get("unit")
        if params.get("memberTrafficRatios") is not None:
            self.memberTrafficRatios = []
            for item in params.get("memberTrafficRatios"):
                obj = LagMemberTrafficRatio(item)
                self.memberTrafficRatios.append(obj)


class LagMemberTrafficRatio(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.portId = None
        self.portName = None
        self.inPercentage = None
        self.outPercentage = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.portName = params.get("portName")
        self.inPercentage = params.get("inPercentage")
        self.outPercentage = params.get("outPercentage")


class DescribeLagsRequest(AbstractModel):
    def __init__(self):
        self.pageSize = None
        self.pageNum = None
        self.lagIds = None
        self.lagName = None
        self.dcId = None
        self.resourceGroupId = None

    def _deserialize(self, params):
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")
        self.lagIds = params.get("lagIds")
        self.lagName = params.get("lagName")
        self.dcId = params.get("dcId")
        self.resourceGroupId = params.get("resourceGroupId")


class DescribeLagsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.totalCount = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.totalCount = params.get("totalCount")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = LagDetail(item)
                self.dataSet.append(obj)


class LagDetail(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.lagId = None
        self.lagName = None
        self.dcId = None
        self.dcName = None
        self.cityName = None
        self.areaName = None
        self.portType = None
        self.portCategory = None
        self.totalBandwidth = None
        self.usedBandwidth = None
        self.lagStatus = None
        self.connectionStatus = None
        self.memberCount = None
        self.memberUpCount = None
        self.businessCount = None
        self.isDeletable = None
        self.isShared = None
        self.members = None
        self.createdTime = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")
        self.lagName = params.get("lagName")
        self.dcId = params.get("dcId")
        self.dcName = params.get("dcName")
        self.cityName = params.get("cityName")
        self.areaName = params.get("areaName")
        self.portType = params.get("portType")
        self.portCategory = params.get("portCategory")
        self.totalBandwidth = params.get("totalBandwidth")
        self.usedBandwidth = params.get("usedBandwidth")
        self.lagStatus = params.get("lagStatus")
        self.connectionStatus = params.get("connectionStatus")
        self.memberCount = params.get("memberCount")
        self.memberUpCount = params.get("memberUpCount")
        self.businessCount = params.get("businessCount")
        self.isDeletable = params.get("isDeletable")
        self.isShared = params.get("isShared")
        if params.get("members") is not None:
            self.members = []
            for item in params.get("members"):
                obj = LagMember(item)
                self.members.append(obj)
        self.createdTime = params.get("createdTime")


class LagMember(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.portId = None
        self.portName = None
        self.physicalStatus = None
        self.memberStatus = None
        self.lacpStatus = None
        self.joinTime = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.portName = params.get("portName")
        self.physicalStatus = params.get("physicalStatus")
        self.memberStatus = params.get("memberStatus")
        self.lacpStatus = params.get("lacpStatus")
        self.joinTime = params.get("joinTime")


class CreateLagRequest(AbstractModel):
    def __init__(self):
        self.portId = None
        self.lagName = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.lagName = params.get("lagName")


class CreateLagResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.lagId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.lagId = params.get("lagId")


class ModifyLagAttributeRequest(AbstractModel):
    def __init__(self):
        self.lagId = None
        self.lagName = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")
        self.lagName = params.get("lagName")


class ModifyLagAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeLagAvailablePortsRequest(AbstractModel):
    def __init__(self):
        self.lagId = None

    def _deserialize(self, params):
        self.lagId = params.get("lagId")


class DescribeLagAvailablePortsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.dataSet = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("dataSet") is not None:
            self.dataSet = []
            for item in params.get("dataSet"):
                obj = LagAvailablePort(item)
                self.dataSet.append(obj)


class LagAvailablePort(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.portId = None
        self.portName = None
        self.portType = None
        self.physicalStatus = None
        self.cityName = None

    def _deserialize(self, params):
        self.portId = params.get("portId")
        self.portName = params.get("portName")
        self.portType = params.get("portType")
        self.physicalStatus = params.get("physicalStatus")
        self.cityName = params.get("cityName")


