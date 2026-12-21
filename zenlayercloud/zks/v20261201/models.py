#  Zenlayer.com Inc.
#  Copyright (c) 2014-2024 All Rights Reserved.
from zenlayercloud.common.abstract_model import AbstractModel
import warnings

class DescribeKubernetesServiceStatusRequest(AbstractModel):
    def __init__(self):
        pass

    def _deserialize(self, params):
        pass


class DescribeKubernetesServiceStatusResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.enabled = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.enabled = params.get("enabled")


class EnableKubernetesServiceRequest(AbstractModel):
    def __init__(self):
        pass

    def _deserialize(self, params):
        pass


class EnableKubernetesServiceResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeClusterRegionsRequest(AbstractModel):
    def __init__(self):
        pass

    def _deserialize(self, params):
        pass


class DescribeClusterRegionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.regions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("regions") is not None:
            self.regions = []
            for item in params.get("regions"):
                obj = ClusterRegion(item)
                self.regions.append(obj)


class ClusterRegion(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.regionId = None
        self.regionName = None
        self.location = None
        self.cityCode = None
        self.countryCode = None
        self.timezone = None
        self.areaName = None
        self.areaTitle = None
        self.administrativeRegion = None

    def _deserialize(self, params):
        self.regionId = params.get("regionId")
        self.regionName = params.get("regionName")
        self.location = params.get("location")
        self.cityCode = params.get("cityCode")
        self.countryCode = params.get("countryCode")
        self.timezone = params.get("timezone")
        self.areaName = params.get("areaName")
        self.areaTitle = params.get("areaTitle")
        self.administrativeRegion = params.get("administrativeRegion")


class DescribeClusterSpecsRequest(AbstractModel):
    def __init__(self):
        self.regionId = None

    def _deserialize(self, params):
        self.regionId = params.get("regionId")


class DescribeClusterSpecsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.specs = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("specs") is not None:
            self.specs = []
            for item in params.get("specs"):
                obj = ClusterSpecInfo(item)
                self.specs.append(obj)


class ClusterSpecInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.clusterSpec = None
        self.specName = None
        self.description = None
        self.podRate = None
        self.apiServerMaxInflightRequests = None
        self.etcdStorageGiB = None
        self.price = None

    def _deserialize(self, params):
        self.clusterSpec = params.get("clusterSpec")
        self.specName = params.get("specName")
        self.description = params.get("description")
        self.podRate = params.get("podRate")
        self.apiServerMaxInflightRequests = params.get("apiServerMaxInflightRequests")
        self.etcdStorageGiB = params.get("etcdStorageGiB")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))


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


class DescribeKubernetesVersionsRequest(AbstractModel):
    def __init__(self):
        self.regionId = None
        self.queryMode = None
        self.kubernetesVersion = None
        self.queryUpgradableVersion = None

    def _deserialize(self, params):
        self.regionId = params.get("regionId")
        self.queryMode = params.get("queryMode")
        self.kubernetesVersion = params.get("kubernetesVersion")
        self.queryUpgradableVersion = params.get("queryUpgradableVersion")


class DescribeKubernetesVersionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.versions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("versions") is not None:
            self.versions = []
            for item in params.get("versions"):
                obj = KubernetesVersion(item)
                self.versions.append(obj)


class KubernetesVersion(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.version = None
        self.creatable = None
        self.releaseTime = None
        self.expirationTime = None
        self.upgradableVersions = None
        self.runtimes = None

    def _deserialize(self, params):
        self.version = params.get("version")
        self.creatable = params.get("creatable")
        self.releaseTime = params.get("releaseTime")
        self.expirationTime = params.get("expirationTime")
        self.upgradableVersions = params.get("upgradableVersions")
        if params.get("runtimes") is not None:
            self.runtimes = []
            for item in params.get("runtimes"):
                obj = KubernetesVersionRuntime(item)
                self.runtimes.append(obj)


class KubernetesVersionRuntime(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.name = None
        self.version = None
        self.defaultVersion = None

    def _deserialize(self, params):
        self.name = params.get("name")
        self.version = params.get("version")
        self.defaultVersion = params.get("defaultVersion")


class InquiryPriceCreateClusterRequest(AbstractModel):
    def __init__(self):
        self.regionId = None
        self.clusterSpec = None
        self.endpointPublicAccess = None
        self.natGatewayEnabled = None
        self.marketingOptions = None
        self.internetChargeType = None
        self.networkLineType = None
        self.bandwidthMbps = None
        self.bandwidthClusterId = None
        self.trafficPackageSize = None

    def _deserialize(self, params):
        self.regionId = params.get("regionId")
        self.clusterSpec = params.get("clusterSpec")
        self.endpointPublicAccess = params.get("endpointPublicAccess")
        self.natGatewayEnabled = params.get("natGatewayEnabled")
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))
        self.internetChargeType = params.get("internetChargeType")
        self.networkLineType = params.get("networkLineType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.bandwidthClusterId = params.get("bandwidthClusterId")
        self.trafficPackageSize = params.get("trafficPackageSize")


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


class InquiryPriceCreateClusterResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.clusterPrice = None
        self.resourcePrices = None
        self.discountCodeStatus = None
        self.clusterPriceDiscounts = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("clusterPrice") is not None:
            self.clusterPrice = PriceItem(params.get("clusterPrice"))
        if params.get("resourcePrices") is not None:
            self.resourcePrices = []
            for item in params.get("resourcePrices"):
                obj = ClusterResourcePrice(item)
                self.resourcePrices.append(obj)
        self.discountCodeStatus = params.get("discountCodeStatus")
        if params.get("clusterPriceDiscounts") is not None:
            self.clusterPriceDiscounts = []
            for item in params.get("clusterPriceDiscounts"):
                obj = ClusterPriceDiscount(item)
                self.clusterPriceDiscounts.append(obj)


class ClusterResourcePrice(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.resourceType = None
        self.resourceRole = None
        self.priceType = None
        self.trafficType = None
        self.price = None

    def _deserialize(self, params):
        self.resourceType = params.get("resourceType")
        self.resourceRole = params.get("resourceRole")
        self.priceType = params.get("priceType")
        self.trafficType = params.get("trafficType")
        if params.get("price") is not None:
            self.price = PriceItem(params.get("price"))


class ClusterPriceDiscount(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.discountName = None
        self.strength = None
        self.deductionAmount = None
        self.discountCodeStatus = None
        self.promotionSaleCycle = None
        self.promotionSaleCycleUnit = None

    def _deserialize(self, params):
        self.discountName = params.get("discountName")
        self.strength = params.get("strength")
        self.deductionAmount = params.get("deductionAmount")
        self.discountCodeStatus = params.get("discountCodeStatus")
        self.promotionSaleCycle = params.get("promotionSaleCycle")
        self.promotionSaleCycleUnit = params.get("promotionSaleCycleUnit")


class CreateClusterRequest(AbstractModel):
    def __init__(self):
        self.regionId = None
        self.clusterName = None
        self.clusterSpec = None
        self.kubernetesVersion = None
        self.vpcId = None
        self.subnetId = None
        self.podSubnetIds = None
        self.securityGroupId = None
        self.serviceCidr = None
        self.containerNetworkType = None
        self.proxyMode = None
        self.endpointPublicAccess = None
        self.natGatewayEnabled = None
        self.addons = None
        self.timezone = None
        self.resourceGroupId = None
        self.tags = None
        self.marketingOptions = None
        self.internetChargeType = None
        self.networkLineType = None
        self.bandwidthMbps = None
        self.bandwidthClusterId = None
        self.trafficPackageSize = None
        self.maintenanceConfig = None
        self.dryRun = None
        self.clientToken = None

    def _deserialize(self, params):
        self.regionId = params.get("regionId")
        self.clusterName = params.get("clusterName")
        self.clusterSpec = params.get("clusterSpec")
        self.kubernetesVersion = params.get("kubernetesVersion")
        self.vpcId = params.get("vpcId")
        self.subnetId = params.get("subnetId")
        self.podSubnetIds = params.get("podSubnetIds")
        self.securityGroupId = params.get("securityGroupId")
        self.serviceCidr = params.get("serviceCidr")
        self.containerNetworkType = params.get("containerNetworkType")
        self.proxyMode = params.get("proxyMode")
        self.endpointPublicAccess = params.get("endpointPublicAccess")
        self.natGatewayEnabled = params.get("natGatewayEnabled")
        if params.get("addons") is not None:
            self.addons = []
            for item in params.get("addons"):
                obj = AddonConfig(item)
                self.addons.append(obj)
        self.timezone = params.get("timezone")
        self.resourceGroupId = params.get("resourceGroupId")
        if params.get("tags") is not None:
            self.tags = TagAssociation(params.get("tags"))
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))
        self.internetChargeType = params.get("internetChargeType")
        self.networkLineType = params.get("networkLineType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.bandwidthClusterId = params.get("bandwidthClusterId")
        self.trafficPackageSize = params.get("trafficPackageSize")
        if params.get("maintenanceConfig") is not None:
            self.maintenanceConfig = MaintenanceConfig(params.get("maintenanceConfig"))
        self.dryRun = params.get("dryRun")
        self.clientToken = params.get("clientToken")


class AddonConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.addonName = None
        self.version = None
        self.config = None
        self.disabled = None

    def _deserialize(self, params):
        self.addonName = params.get("addonName")
        self.version = params.get("version")
        self.config = params.get("config")
        self.disabled = params.get("disabled")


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


class MaintenanceConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.weeklyDays = None
        self.startTime = None
        self.durationHours = None

    def _deserialize(self, params):
        self.weeklyDays = params.get("weeklyDays")
        self.startTime = params.get("startTime")
        self.durationHours = params.get("durationHours")


class CreateClusterResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.clusterId = None
        self.taskId = None
        self.orderNumber = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.clusterId = params.get("clusterId")
        self.taskId = params.get("taskId")
        self.orderNumber = params.get("orderNumber")


class DescribeClustersRequest(AbstractModel):
    def __init__(self):
        self.clusterIds = None
        self.clusterName = None
        self.regionIds = None
        self.vpcId = None
        self.clusterSpecs = None
        self.clusterStatuses = None
        self.resourceGroupId = None
        self.tagKeys = None
        self.tags = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.clusterIds = params.get("clusterIds")
        self.clusterName = params.get("clusterName")
        self.regionIds = params.get("regionIds")
        self.vpcId = params.get("vpcId")
        self.clusterSpecs = params.get("clusterSpecs")
        self.clusterStatuses = params.get("clusterStatuses")
        self.resourceGroupId = params.get("resourceGroupId")
        self.tagKeys = params.get("tagKeys")
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = Tag(item)
                self.tags.append(obj)
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeClustersResponse(AbstractModel):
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
                obj = ClusterInfo(item)
                self.dataSet.append(obj)


class ClusterInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.clusterId = None
        self.clusterName = None
        self.regionId = None
        self.vpcId = None
        self.vpcCidr = None
        self.subnetId = None
        self.subnetCidr = None
        self.podSubnets = None
        self.securityGroupId = None
        self.natGatewayEnabled = None
        self.clusterSpec = None
        self.specName = None
        self.clusterStatus = None
        self.initVersion = None
        self.currentVersion = None
        self.containerNetworkType = None
        self.serviceCidr = None
        self.proxyMode = None
        self.endpointPublicAccess = None
        self.apiServerEndpoint = None
        self.nodeCount = None
        self.timezone = None
        self.resourceGroup = None
        self.tags = None
        self.recycleInfo = None
        self.maintenancePolicy = None
        self.createTime = None
        self.updateTime = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.clusterName = params.get("clusterName")
        self.regionId = params.get("regionId")
        self.vpcId = params.get("vpcId")
        self.vpcCidr = params.get("vpcCidr")
        self.subnetId = params.get("subnetId")
        self.subnetCidr = params.get("subnetCidr")
        if params.get("podSubnets") is not None:
            self.podSubnets = []
            for item in params.get("podSubnets"):
                obj = ClusterPodSubnet(item)
                self.podSubnets.append(obj)
        self.securityGroupId = params.get("securityGroupId")
        self.natGatewayEnabled = params.get("natGatewayEnabled")
        self.clusterSpec = params.get("clusterSpec")
        self.specName = params.get("specName")
        self.clusterStatus = params.get("clusterStatus")
        self.initVersion = params.get("initVersion")
        self.currentVersion = params.get("currentVersion")
        self.containerNetworkType = params.get("containerNetworkType")
        self.serviceCidr = params.get("serviceCidr")
        self.proxyMode = params.get("proxyMode")
        self.endpointPublicAccess = params.get("endpointPublicAccess")
        if params.get("apiServerEndpoint") is not None:
            self.apiServerEndpoint = ApiServerEndpoint(params.get("apiServerEndpoint"))
        self.nodeCount = params.get("nodeCount")
        self.timezone = params.get("timezone")
        if params.get("resourceGroup") is not None:
            self.resourceGroup = ResourceGroupInfo(params.get("resourceGroup"))
        if params.get("tags") is not None:
            self.tags = Tags(params.get("tags"))
        if params.get("recycleInfo") is not None:
            self.recycleInfo = ClusterRecycleInfo(params.get("recycleInfo"))
        if params.get("maintenancePolicy") is not None:
            self.maintenancePolicy = MaintenancePolicyInfo(params.get("maintenancePolicy"))
        self.createTime = params.get("createTime")
        self.updateTime = params.get("updateTime")


class ClusterPodSubnet(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.subnetId = None
        self.subnetCidr = None

    def _deserialize(self, params):
        self.subnetId = params.get("subnetId")
        self.subnetCidr = params.get("subnetCidr")


class ApiServerEndpoint(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.intranetEndpoint = None
        self.internetEndpoint = None

    def _deserialize(self, params):
        self.intranetEndpoint = params.get("intranetEndpoint")
        self.internetEndpoint = params.get("internetEndpoint")


class ResourceGroupInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.resourceGroupId = None
        self.resourceGroupName = None

    def _deserialize(self, params):
        self.resourceGroupId = params.get("resourceGroupId")
        self.resourceGroupName = params.get("resourceGroupName")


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


class ClusterRecycleInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.status = None
        self.recycleTime = None
        self.processing = None

    def _deserialize(self, params):
        self.status = params.get("status")
        self.recycleTime = params.get("recycleTime")
        self.processing = params.get("processing")


class MaintenancePolicyInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.weeklyDays = None
        self.startTime = None
        self.durationHours = None
        self.nextWindowStartTime = None
        self.nextPlannedMaintenanceTime = None

    def _deserialize(self, params):
        self.weeklyDays = params.get("weeklyDays")
        self.startTime = params.get("startTime")
        self.durationHours = params.get("durationHours")
        self.nextWindowStartTime = params.get("nextWindowStartTime")
        self.nextPlannedMaintenanceTime = params.get("nextPlannedMaintenanceTime")


class DescribeClusterDetailRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")


class DescribeClusterDetailResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.cluster = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("cluster") is not None:
            self.cluster = ClusterInfo(params.get("cluster"))


class DescribeClusterResourcesRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")


class DescribeClusterResourcesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.resources = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("resources") is not None:
            self.resources = []
            for item in params.get("resources"):
                obj = ClusterResource(item)
                self.resources.append(obj)


class ClusterResource(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.resourceType = None
        self.resourceRole = None
        self.instanceId = None
        self.creatorType = None
        self.resourceStatus = None
        self.deleteByDefault = None
        self.changeable = None
        self.sharedClusters = None
        self.createTime = None

    def _deserialize(self, params):
        self.resourceType = params.get("resourceType")
        self.resourceRole = params.get("resourceRole")
        self.instanceId = params.get("instanceId")
        self.creatorType = params.get("creatorType")
        self.resourceStatus = params.get("resourceStatus")
        self.deleteByDefault = params.get("deleteByDefault")
        self.changeable = params.get("changeable")
        if params.get("sharedClusters") is not None:
            self.sharedClusters = []
            for item in params.get("sharedClusters"):
                obj = SharedCluster(item)
                self.sharedClusters.append(obj)
        self.createTime = params.get("createTime")


class SharedCluster(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.clusterId = None
        self.clusterName = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.clusterName = params.get("clusterName")


class InquiryPriceModifyClusterEndpointRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.internetChargeType = None
        self.networkLineType = None
        self.bandwidthMbps = None
        self.bandwidthClusterId = None
        self.trafficPackageSize = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.internetChargeType = params.get("internetChargeType")
        self.networkLineType = params.get("networkLineType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.bandwidthClusterId = params.get("bandwidthClusterId")
        self.trafficPackageSize = params.get("trafficPackageSize")


class InquiryPriceModifyClusterEndpointResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.resourcePrices = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("resourcePrices") is not None:
            self.resourcePrices = []
            for item in params.get("resourcePrices"):
                obj = ClusterResourcePrice(item)
                self.resourcePrices.append(obj)


class ModifyClusterEndpointRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.endpointPublicAccess = None
        self.eipId = None
        self.internetChargeType = None
        self.networkLineType = None
        self.bandwidthMbps = None
        self.bandwidthClusterId = None
        self.trafficPackageSize = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.endpointPublicAccess = params.get("endpointPublicAccess")
        self.eipId = params.get("eipId")
        self.internetChargeType = params.get("internetChargeType")
        self.networkLineType = params.get("networkLineType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.bandwidthClusterId = params.get("bandwidthClusterId")
        self.trafficPackageSize = params.get("trafficPackageSize")


class ModifyClusterEndpointResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None
        self.apiServerInterruption = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")
        self.apiServerInterruption = params.get("apiServerInterruption")


class ModifyClusterAttributeRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.clusterName = None
        self.weeklyDays = None
        self.startTime = None
        self.durationHours = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.clusterName = params.get("clusterName")
        self.weeklyDays = params.get("weeklyDays")
        self.startTime = params.get("startTime")
        self.durationHours = params.get("durationHours")


class ModifyClusterAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeleteClusterRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.retainResources = None
        self.retainLoadBalancers = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.retainResources = params.get("retainResources")
        self.retainLoadBalancers = params.get("retainLoadBalancers")


class DeleteClusterResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")


class DescribeWorkerImagesRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")


class DescribeWorkerImagesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.images = None
        self.runtimes = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("images") is not None:
            self.images = []
            for item in params.get("images"):
                obj = WorkerImageInfo(item)
                self.images.append(obj)
        if params.get("runtimes") is not None:
            self.runtimes = []
            for item in params.get("runtimes"):
                obj = KubernetesVersionRuntime(item)
                self.runtimes.append(obj)


class WorkerImageInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.imageId = None
        self.imageName = None
        self.osName = None
        self.osDistro = None
        self.osVersion = None
        self.kubernetesVersion = None
        self.minSystemDiskSize = None
        self.description = None
        self.createTime = None

    def _deserialize(self, params):
        self.imageId = params.get("imageId")
        self.imageName = params.get("imageName")
        self.osName = params.get("osName")
        self.osDistro = params.get("osDistro")
        self.osVersion = params.get("osVersion")
        self.kubernetesVersion = params.get("kubernetesVersion")
        self.minSystemDiskSize = params.get("minSystemDiskSize")
        self.description = params.get("description")
        self.createTime = params.get("createTime")


class CreateNodePoolRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.nodePoolName = None
        self.zoneIds = None
        self.instanceTypes = None
        self.imageId = None
        self.imageSource = None
        self.runtime = None
        self.runtimeVersion = None
        self.subnetId = None
        self.securityGroupId = None
        self.publicNetwork = None
        self.systemDisk = None
        self.dataDisks = None
        self.keyPairId = None
        self.password = None
        self.desiredSize = None
        self.kubernetesConfig = None
        self.tags = None
        self.marketingOptions = None
        self.clientToken = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.nodePoolName = params.get("nodePoolName")
        self.zoneIds = params.get("zoneIds")
        self.instanceTypes = params.get("instanceTypes")
        self.imageId = params.get("imageId")
        self.imageSource = params.get("imageSource")
        self.runtime = params.get("runtime")
        self.runtimeVersion = params.get("runtimeVersion")
        self.subnetId = params.get("subnetId")
        self.securityGroupId = params.get("securityGroupId")
        if params.get("publicNetwork") is not None:
            self.publicNetwork = NodePoolPublicNetwork(params.get("publicNetwork"))
        if params.get("systemDisk") is not None:
            self.systemDisk = DiskSpec(params.get("systemDisk"))
        if params.get("dataDisks") is not None:
            self.dataDisks = []
            for item in params.get("dataDisks"):
                obj = DiskSpec(item)
                self.dataDisks.append(obj)
        self.keyPairId = params.get("keyPairId")
        self.password = params.get("password")
        self.desiredSize = params.get("desiredSize")
        if params.get("kubernetesConfig") is not None:
            self.kubernetesConfig = NodePoolK8sNodeConfig(params.get("kubernetesConfig"))
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = NodePoolTag(item)
                self.tags.append(obj)
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))
        self.clientToken = params.get("clientToken")


class NodePoolPublicNetwork(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.enabled = None
        self.internetChargeType = None
        self.networkLineType = None
        self.bandwidthMbps = None
        self.bandwidthClusterId = None
        self.trafficPackageSize = None

    def _deserialize(self, params):
        self.enabled = params.get("enabled")
        self.internetChargeType = params.get("internetChargeType")
        self.networkLineType = params.get("networkLineType")
        self.bandwidthMbps = params.get("bandwidthMbps")
        self.bandwidthClusterId = params.get("bandwidthClusterId")
        self.trafficPackageSize = params.get("trafficPackageSize")


class DiskSpec(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.diskSize = None
        self.diskCategory = None
        self.burstingEnabled = None
        self.diskAmount = None
        self.runtimeDisk = None
        self.mountPoint = None
        self.format = None

    def _deserialize(self, params):
        self.diskSize = params.get("diskSize")
        self.diskCategory = params.get("diskCategory")
        self.burstingEnabled = params.get("burstingEnabled")
        self.diskAmount = params.get("diskAmount")
        self.runtimeDisk = params.get("runtimeDisk")
        self.mountPoint = params.get("mountPoint")
        self.format = params.get("format")


class NodePoolK8sNodeConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.labels = None
        self.taints = None
        self.kubeletConfig = None
        self.containerdConfig = None
        self.initScript = None

    def _deserialize(self, params):
        if params.get("labels") is not None:
            self.labels = []
            for item in params.get("labels"):
                obj = NodeLabel(item)
                self.labels.append(obj)
        if params.get("taints") is not None:
            self.taints = []
            for item in params.get("taints"):
                obj = NodeTaint(item)
                self.taints.append(obj)
        if params.get("kubeletConfig") is not None:
            self.kubeletConfig = NodePoolKubeletConfig(params.get("kubeletConfig"))
        if params.get("containerdConfig") is not None:
            self.containerdConfig = NodePoolContainerdConfig(params.get("containerdConfig"))
        self.initScript = params.get("initScript")


class NodeLabel(AbstractModel):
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


class NodeTaint(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.key = None
        self.value = None
        self.effect = None

    def _deserialize(self, params):
        self.key = params.get("key")
        self.value = params.get("value")
        self.effect = params.get("effect")


class NodePoolKubeletConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.cpuManagerPolicy = None
        self.topologyManagerPolicy = None
        self.maxPods = None
        self.cpuCFSQuota = None
        self.podPidsLimit = None
        self.kubeAPIQPS = None
        self.kubeAPIBurst = None
        self.eventRecordQPS = None
        self.eventBurst = None
        self.registryPullQPS = None
        self.registryBurst = None
        self.serializeImagePulls = None
        self.containerLogMaxSize = None
        self.containerLogMaxFiles = None
        self.containerLogMaxWorkers = None
        self.containerLogMonitorInterval = None
        self.imageGCHighThresholdPercent = None
        self.imageGCLowThresholdPercent = None
        self.readOnlyPort = None
        self.configMapAndSecretChangeDetectionStrategy = None
        self.allowedUnsafeSysctls = None
        self.featureGates = None
        self.kubeReserved = None
        self.systemReserved = None
        self.evictionHard = None
        self.evictionSoft = None
        self.evictionSoftGracePeriod = None

    def _deserialize(self, params):
        self.cpuManagerPolicy = params.get("cpuManagerPolicy")
        self.topologyManagerPolicy = params.get("topologyManagerPolicy")
        self.maxPods = params.get("maxPods")
        self.cpuCFSQuota = params.get("cpuCFSQuota")
        self.podPidsLimit = params.get("podPidsLimit")
        self.kubeAPIQPS = params.get("kubeAPIQPS")
        self.kubeAPIBurst = params.get("kubeAPIBurst")
        self.eventRecordQPS = params.get("eventRecordQPS")
        self.eventBurst = params.get("eventBurst")
        self.registryPullQPS = params.get("registryPullQPS")
        self.registryBurst = params.get("registryBurst")
        self.serializeImagePulls = params.get("serializeImagePulls")
        self.containerLogMaxSize = params.get("containerLogMaxSize")
        self.containerLogMaxFiles = params.get("containerLogMaxFiles")
        self.containerLogMaxWorkers = params.get("containerLogMaxWorkers")
        self.containerLogMonitorInterval = params.get("containerLogMonitorInterval")
        self.imageGCHighThresholdPercent = params.get("imageGCHighThresholdPercent")
        self.imageGCLowThresholdPercent = params.get("imageGCLowThresholdPercent")
        self.readOnlyPort = params.get("readOnlyPort")
        self.configMapAndSecretChangeDetectionStrategy = params.get("configMapAndSecretChangeDetectionStrategy")
        self.allowedUnsafeSysctls = params.get("allowedUnsafeSysctls")
        if params.get("featureGates") is not None:
            self.featureGates = []
            for item in params.get("featureGates"):
                obj = FeatureGate(item)
                self.featureGates.append(obj)
        if params.get("kubeReserved") is not None:
            self.kubeReserved = ResourceReservation(params.get("kubeReserved"))
        if params.get("systemReserved") is not None:
            self.systemReserved = ResourceReservation(params.get("systemReserved"))
        if params.get("evictionHard") is not None:
            self.evictionHard = EvictionSignals(params.get("evictionHard"))
        if params.get("evictionSoft") is not None:
            self.evictionSoft = EvictionSignals(params.get("evictionSoft"))
        if params.get("evictionSoftGracePeriod") is not None:
            self.evictionSoftGracePeriod = EvictionSignals(params.get("evictionSoftGracePeriod"))


class FeatureGate(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.name = None
        self.enabled = None

    def _deserialize(self, params):
        self.name = params.get("name")
        self.enabled = params.get("enabled")


class ResourceReservation(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.cpu = None
        self.memory = None
        self.ephemeralStorage = None
        self.pid = None

    def _deserialize(self, params):
        self.cpu = params.get("cpu")
        self.memory = params.get("memory")
        self.ephemeralStorage = params.get("ephemeralStorage")
        self.pid = params.get("pid")


class EvictionSignals(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.memoryAvailable = None
        self.nodefsAvailable = None
        self.nodefsInodesFree = None
        self.imagefsAvailable = None
        self.imagefsInodesFree = None
        self.pidAvailable = None

    def _deserialize(self, params):
        self.memoryAvailable = params.get("memoryAvailable")
        self.nodefsAvailable = params.get("nodefsAvailable")
        self.nodefsInodesFree = params.get("nodefsInodesFree")
        self.imagefsAvailable = params.get("imagefsAvailable")
        self.imagefsInodesFree = params.get("imagefsInodesFree")
        self.pidAvailable = params.get("pidAvailable")


class NodePoolContainerdConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.registryMirrors = None
        self.insecureRegistries = None
        self.maxConcurrentDownloads = None

    def _deserialize(self, params):
        if params.get("registryMirrors") is not None:
            self.registryMirrors = []
            for item in params.get("registryMirrors"):
                obj = RegistryMirror(item)
                self.registryMirrors.append(obj)
        self.insecureRegistries = params.get("insecureRegistries")
        self.maxConcurrentDownloads = params.get("maxConcurrentDownloads")


class RegistryMirror(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.host = None
        self.mirrors = None

    def _deserialize(self, params):
        self.host = params.get("host")
        if params.get("mirrors") is not None:
            self.mirrors = []
            for item in params.get("mirrors"):
                obj = Mirror(item)
                self.mirrors.append(obj)


class Mirror(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.url = None
        self.overridePath = None

    def _deserialize(self, params):
        self.url = params.get("url")
        self.overridePath = params.get("overridePath")


class NodePoolTag(AbstractModel):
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


class CreateNodePoolResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.nodePoolId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.nodePoolId = params.get("nodePoolId")
        self.taskId = params.get("taskId")


class ScaleNodePoolRequest(AbstractModel):
    def __init__(self):
        self.nodePoolId = None
        self.count = None
        self.marketingOptions = None
        self.clientToken = None

    def _deserialize(self, params):
        self.nodePoolId = params.get("nodePoolId")
        self.count = params.get("count")
        if params.get("marketingOptions") is not None:
            self.marketingOptions = MarketingInfo(params.get("marketingOptions"))
        self.clientToken = params.get("clientToken")


class ScaleNodePoolResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")


class DescribeNodePoolsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.nodePoolIds = None
        self.nodePoolName = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.nodePoolIds = params.get("nodePoolIds")
        self.nodePoolName = params.get("nodePoolName")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeNodePoolsResponse(AbstractModel):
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
                obj = NodePoolInfo(item)
                self.dataSet.append(obj)


class NodePoolInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.nodePoolId = None
        self.nodePoolName = None
        self.clusterId = None
        self.nodePoolStatus = None
        self.zoneIds = None
        self.instanceTypes = None
        self.imageId = None
        self.imageSource = None
        self.imageName = None
        self.subnetId = None
        self.securityGroupId = None
        self.publicNetwork = None
        self.systemDisk = None
        self.dataDisks = None
        self.loginType = None
        self.keyPairId = None
        self.kubernetesConfig = None
        self.runtime = None
        self.runtimeVersion = None
        self.tags = None
        self.desiredSize = None
        self.totalNodeCount = None
        self.readyNodeCount = None
        self.failedNodeCount = None
        self.createTime = None

    def _deserialize(self, params):
        self.nodePoolId = params.get("nodePoolId")
        self.nodePoolName = params.get("nodePoolName")
        self.clusterId = params.get("clusterId")
        self.nodePoolStatus = params.get("nodePoolStatus")
        self.zoneIds = params.get("zoneIds")
        self.instanceTypes = params.get("instanceTypes")
        self.imageId = params.get("imageId")
        self.imageSource = params.get("imageSource")
        self.imageName = params.get("imageName")
        self.subnetId = params.get("subnetId")
        self.securityGroupId = params.get("securityGroupId")
        if params.get("publicNetwork") is not None:
            self.publicNetwork = NodePoolPublicNetwork(params.get("publicNetwork"))
        if params.get("systemDisk") is not None:
            self.systemDisk = DiskSpec(params.get("systemDisk"))
        if params.get("dataDisks") is not None:
            self.dataDisks = []
            for item in params.get("dataDisks"):
                obj = DiskSpec(item)
                self.dataDisks.append(obj)
        self.loginType = params.get("loginType")
        self.keyPairId = params.get("keyPairId")
        if params.get("kubernetesConfig") is not None:
            self.kubernetesConfig = NodePoolK8sNodeConfig(params.get("kubernetesConfig"))
        self.runtime = params.get("runtime")
        self.runtimeVersion = params.get("runtimeVersion")
        if params.get("tags") is not None:
            self.tags = []
            for item in params.get("tags"):
                obj = NodePoolTag(item)
                self.tags.append(obj)
        self.desiredSize = params.get("desiredSize")
        self.totalNodeCount = params.get("totalNodeCount")
        self.readyNodeCount = params.get("readyNodeCount")
        self.failedNodeCount = params.get("failedNodeCount")
        self.createTime = params.get("createTime")


class DescribeClusterNodesRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.nodePoolId = None
        self.nodePoolIds = None
        self.keyword = None
        self.instanceIds = None
        self.nodeNames = None
        self.nodeStatus = None
        self.k8sNodeStatus = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.nodePoolId = params.get("nodePoolId")
        self.nodePoolIds = params.get("nodePoolIds")
        self.keyword = params.get("keyword")
        self.instanceIds = params.get("instanceIds")
        self.nodeNames = params.get("nodeNames")
        self.nodeStatus = params.get("nodeStatus")
        self.k8sNodeStatus = params.get("k8sNodeStatus")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeClusterNodesResponse(AbstractModel):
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
                obj = NodeInfo(item)
                self.dataSet.append(obj)


class NodeInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.nodeId = None
        self.instanceId = None
        self.instanceType = None
        self.zoneId = None
        self.ipAddresses = None
        self.nodePoolId = None
        self.nodePoolName = None
        self.nodeName = None
        self.nodeStatus = None
        self.instanceName = None
        self.instanceStatus = None
        self.instanceState = None
        self.k8sNodeStatus = None
        self.k8sNodeReason = None
        self.k8sNodeReportTime = None
        self.kubeletVersion = None
        self.podCount = None
        self.maxPods = None
        self.errorCode = None
        self.errorMessage = None
        self.createTime = None

    def _deserialize(self, params):
        self.nodeId = params.get("nodeId")
        self.instanceId = params.get("instanceId")
        self.instanceType = params.get("instanceType")
        self.zoneId = params.get("zoneId")
        self.ipAddresses = params.get("ipAddresses")
        self.nodePoolId = params.get("nodePoolId")
        self.nodePoolName = params.get("nodePoolName")
        self.nodeName = params.get("nodeName")
        self.nodeStatus = params.get("nodeStatus")
        self.instanceName = params.get("instanceName")
        self.instanceStatus = params.get("instanceStatus")
        self.instanceState = params.get("instanceState")
        self.k8sNodeStatus = params.get("k8sNodeStatus")
        self.k8sNodeReason = params.get("k8sNodeReason")
        self.k8sNodeReportTime = params.get("k8sNodeReportTime")
        self.kubeletVersion = params.get("kubeletVersion")
        self.podCount = params.get("podCount")
        self.maxPods = params.get("maxPods")
        self.errorCode = params.get("errorCode")
        self.errorMessage = params.get("errorMessage")
        self.createTime = params.get("createTime")


class ModifyNodePoolAttributeRequest(AbstractModel):
    def __init__(self):
        self.nodePoolId = None
        self.nodePoolName = None
        self.securityGroupId = None
        self.subnetId = None
        self.publicNetwork = None
        self.runtime = None
        self.runtimeVersion = None
        self.labels = None
        self.taints = None
        self.kubeletConfig = None
        self.containerdConfig = None

    def _deserialize(self, params):
        self.nodePoolId = params.get("nodePoolId")
        self.nodePoolName = params.get("nodePoolName")
        self.securityGroupId = params.get("securityGroupId")
        self.subnetId = params.get("subnetId")
        if params.get("publicNetwork") is not None:
            self.publicNetwork = NodePoolPublicNetwork(params.get("publicNetwork"))
        self.runtime = params.get("runtime")
        self.runtimeVersion = params.get("runtimeVersion")
        if params.get("labels") is not None:
            self.labels = []
            for item in params.get("labels"):
                obj = NodeLabel(item)
                self.labels.append(obj)
        if params.get("taints") is not None:
            self.taints = []
            for item in params.get("taints"):
                obj = NodeTaint(item)
                self.taints.append(obj)
        if params.get("kubeletConfig") is not None:
            self.kubeletConfig = NodePoolKubeletConfig(params.get("kubeletConfig"))
        if params.get("containerdConfig") is not None:
            self.containerdConfig = NodePoolContainerdConfig(params.get("containerdConfig"))


class ModifyNodePoolAttributeResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class RemoveNodePoolNodesRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.nodePoolId = None
        self.nodeIds = None
        self.drainNode = None
        self.clientToken = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.nodePoolId = params.get("nodePoolId")
        self.nodeIds = params.get("nodeIds")
        self.drainNode = params.get("drainNode")
        self.clientToken = params.get("clientToken")


class RemoveNodePoolNodesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskIds = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskIds = params.get("taskIds")


class DeleteNodePoolRequest(AbstractModel):
    def __init__(self):
        self.nodePoolId = None

    def _deserialize(self, params):
        self.nodePoolId = params.get("nodePoolId")


class DeleteNodePoolResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")


class DescribeNodePoolInstanceTypesRequest(AbstractModel):
    def __init__(self):
        pass

    def _deserialize(self, params):
        pass


class DescribeNodePoolInstanceTypesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.instanceTypes = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("instanceTypes") is not None:
            self.instanceTypes = []
            for item in params.get("instanceTypes"):
                obj = NodePoolInstanceType(item)
                self.instanceTypes.append(obj)


class NodePoolInstanceType(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.instanceType = None
        self.maxPods = None

    def _deserialize(self, params):
        self.instanceType = params.get("instanceType")
        self.maxPods = params.get("maxPods")


class DescribeClusterUserKubeconfigRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.privateIpAddress = None
        self.temporaryDurationMinutes = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.privateIpAddress = params.get("privateIpAddress")
        self.temporaryDurationMinutes = params.get("temporaryDurationMinutes")


class DescribeClusterUserKubeconfigResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.kubeconfig = None
        self.expireTime = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.kubeconfig = params.get("kubeconfig")
        self.expireTime = params.get("expireTime")


class DescribeClusterCredentialsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.userId = None
        self.keyword = None
        self.status = None
        self.endpointType = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.userId = params.get("userId")
        self.keyword = params.get("keyword")
        self.status = params.get("status")
        self.endpointType = params.get("endpointType")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeClusterCredentialsResponse(AbstractModel):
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
                obj = UserCredentialInfo(item)
                self.dataSet.append(obj)


class UserCredentialInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.credentialId = None
        self.userId = None
        self.userName = None
        self.email = None
        self.status = None
        self.credentialMode = None
        self.endpointType = None
        self.createTime = None
        self.expireTime = None

    def _deserialize(self, params):
        self.credentialId = params.get("credentialId")
        self.userId = params.get("userId")
        self.userName = params.get("userName")
        self.email = params.get("email")
        self.status = params.get("status")
        self.credentialMode = params.get("credentialMode")
        self.endpointType = params.get("endpointType")
        self.createTime = params.get("createTime")
        self.expireTime = params.get("expireTime")


class RevokeClusterCredentialRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.credentialId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.credentialId = params.get("credentialId")


class RevokeClusterCredentialResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DeleteClusterCredentialRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.credentialId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.credentialId = params.get("credentialId")


class DeleteClusterCredentialResponse(AbstractModel):
    def __init__(self):
        self.requestId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")


class DescribeAddonsRequest(AbstractModel):
    def __init__(self):
        self.regionId = None
        self.kubernetesVersion = None
        self.clusterId = None

    def _deserialize(self, params):
        self.regionId = params.get("regionId")
        self.kubernetesVersion = params.get("kubernetesVersion")
        self.clusterId = params.get("clusterId")


class DescribeAddonsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.addons = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("addons") is not None:
            self.addons = []
            for item in params.get("addons"):
                obj = AddonInfo(item)
                self.addons.append(obj)


class AddonInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.addonName = None
        self.displayName = None
        self.category = None
        self.description = None
        self.installByDefault = None
        self.required = None
        self.managed = None
        self.dependencies = None
        self.version = None
        self.configSchema = None
        self.supportedActions = None
        self.architecture = None

    def _deserialize(self, params):
        self.addonName = params.get("addonName")
        self.displayName = params.get("displayName")
        self.category = params.get("category")
        self.description = params.get("description")
        self.installByDefault = params.get("installByDefault")
        self.required = params.get("required")
        self.managed = params.get("managed")
        self.dependencies = params.get("dependencies")
        self.version = params.get("version")
        self.configSchema = params.get("configSchema")
        self.supportedActions = params.get("supportedActions")
        self.architecture = params.get("architecture")


class DescribeAddonRequest(AbstractModel):
    def __init__(self):
        self.addonName = None
        self.version = None
        self.regionId = None
        self.kubernetesVersion = None
        self.clusterId = None

    def _deserialize(self, params):
        self.addonName = params.get("addonName")
        self.version = params.get("version")
        self.regionId = params.get("regionId")
        self.kubernetesVersion = params.get("kubernetesVersion")
        self.clusterId = params.get("clusterId")


class DescribeAddonResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.addon = None
        self.newerVersions = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("addon") is not None:
            self.addon = AddonInfo(params.get("addon"))
        if params.get("newerVersions") is not None:
            self.newerVersions = []
            for item in params.get("newerVersions"):
                obj = AddonNewerVersion(item)
                self.newerVersions.append(obj)


class AddonNewerVersion(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.version = None
        self.upgradable = None
        self.minimumClusterVersion = None

    def _deserialize(self, params):
        self.version = params.get("version")
        self.upgradable = params.get("upgradable")
        self.minimumClusterVersion = params.get("minimumClusterVersion")


class DescribeClusterAddonsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")


class DescribeClusterAddonsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.addons = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("addons") is not None:
            self.addons = []
            for item in params.get("addons"):
                obj = ClusterAddonInfo(item)
                self.addons.append(obj)


class ClusterAddonInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.addonName = None
        self.displayName = None
        self.category = None
        self.componentType = None
        self.version = None
        self.managed = None
        self.operationState = None
        self.config = None

    def _deserialize(self, params):
        self.addonName = params.get("addonName")
        self.displayName = params.get("displayName")
        self.category = params.get("category")
        self.componentType = params.get("componentType")
        self.version = params.get("version")
        self.managed = params.get("managed")
        self.operationState = params.get("operationState")
        self.config = params.get("config")


class InstallClusterAddonsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.addons = None
        self.clientToken = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        if params.get("addons") is not None:
            self.addons = []
            for item in params.get("addons"):
                obj = InstallAddonConfig(item)
                self.addons.append(obj)
        self.clientToken = params.get("clientToken")


class InstallAddonConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.addonName = None
        self.version = None
        self.config = None

    def _deserialize(self, params):
        self.addonName = params.get("addonName")
        self.version = params.get("version")
        self.config = params.get("config")


class InstallClusterAddonsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskIds = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskIds = params.get("taskIds")


class ModifyClusterAddonRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.addonName = None
        self.config = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.addonName = params.get("addonName")
        self.config = params.get("config")


class ModifyClusterAddonResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")


class UpgradeClusterAddonsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.addons = None
        self.clientToken = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        if params.get("addons") is not None:
            self.addons = []
            for item in params.get("addons"):
                obj = UpgradeAddonConfig(item)
                self.addons.append(obj)
        self.clientToken = params.get("clientToken")


class UpgradeAddonConfig(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.addonName = None
        self.nextVersion = None
        self.config = None

    def _deserialize(self, params):
        self.addonName = params.get("addonName")
        self.nextVersion = params.get("nextVersion")
        self.config = params.get("config")


class UpgradeClusterAddonsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskIds = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskIds = params.get("taskIds")


class UninstallClusterAddonsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.addonNames = None
        self.clientToken = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.addonNames = params.get("addonNames")
        self.clientToken = params.get("clientToken")


class UninstallClusterAddonsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskIds = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskIds = params.get("taskIds")


class DescribeClusterTasksRequest(AbstractModel):
    def __init__(self):
        self.clusterIds = None
        self.taskIds = None
        self.taskTypes = None
        self.taskStatus = None
        self.targetIds = None
        self.targetName = None
        self.startTime = None
        self.endTime = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.clusterIds = params.get("clusterIds")
        self.taskIds = params.get("taskIds")
        self.taskTypes = params.get("taskTypes")
        self.taskStatus = params.get("taskStatus")
        self.targetIds = params.get("targetIds")
        self.targetName = params.get("targetName")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeClusterTasksResponse(AbstractModel):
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
                obj = TaskInfo(item)
                self.dataSet.append(obj)


class TaskInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.taskId = None
        self.taskType = None
        self.taskStatus = None
        self.targetType = None
        self.targetId = None
        self.targetName = None
        self.initiator = None
        self.parentTaskId = None
        self.currentStage = None
        self.progress = None
        self.errorCode = None
        self.errorMessage = None
        self.errorDetail = None
        self.errorHint = None
        self.errorAction = None
        self.errorActionText = None
        self.errorActionParam = None
        self.createTime = None
        self.updateTime = None
        self.startTime = None
        self.endTime = None

    def _deserialize(self, params):
        self.taskId = params.get("taskId")
        self.taskType = params.get("taskType")
        self.taskStatus = params.get("taskStatus")
        self.targetType = params.get("targetType")
        self.targetId = params.get("targetId")
        self.targetName = params.get("targetName")
        self.initiator = params.get("initiator")
        self.parentTaskId = params.get("parentTaskId")
        self.currentStage = params.get("currentStage")
        self.progress = params.get("progress")
        self.errorCode = params.get("errorCode")
        self.errorMessage = params.get("errorMessage")
        self.errorDetail = params.get("errorDetail")
        self.errorHint = params.get("errorHint")
        self.errorAction = params.get("errorAction")
        self.errorActionText = params.get("errorActionText")
        self.errorActionParam = params.get("errorActionParam")
        self.createTime = params.get("createTime")
        self.updateTime = params.get("updateTime")
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")


class DescribeClusterTaskDetailRequest(AbstractModel):
    def __init__(self):
        self.taskId = None

    def _deserialize(self, params):
        self.taskId = params.get("taskId")


class DescribeClusterTaskDetailResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.task = None
        self.parameters = None
        self.stages = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("task") is not None:
            self.task = TaskInfo(params.get("task"))
        self.parameters = params.get("parameters")
        if params.get("stages") is not None:
            self.stages = []
            for item in params.get("stages"):
                obj = TaskStage(item)
                self.stages.append(obj)


class TaskStage(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.stageName = None
        self.stageStatus = None
        self.message = None
        self.outputs = None
        self.startTime = None
        self.endTime = None

    def _deserialize(self, params):
        self.stageName = params.get("stageName")
        self.stageStatus = params.get("stageStatus")
        self.message = params.get("message")
        if params.get("outputs") is not None:
            self.outputs = []
            for item in params.get("outputs"):
                obj = TaskStageOutput(item)
                self.outputs.append(obj)
        self.startTime = params.get("startTime")
        self.endTime = params.get("endTime")


class TaskStageOutput(AbstractModel):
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


class DescribeClusterRolesRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.namespace = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.namespace = params.get("namespace")


class DescribeClusterRolesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.roles = None
        self.customRolesAvailable = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("roles") is not None:
            self.roles = []
            for item in params.get("roles"):
                obj = ClusterRoleInfo(item)
                self.roles.append(obj)
        self.customRolesAvailable = params.get("customRolesAvailable")


class ClusterRoleInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.roleId = None
        self.roleName = None
        self.description = None
        self.custom = None
        self.roleKind = None
        self.namespace = None

    def _deserialize(self, params):
        self.roleId = params.get("roleId")
        self.roleName = params.get("roleName")
        self.description = params.get("description")
        self.custom = params.get("custom")
        self.roleKind = params.get("roleKind")
        self.namespace = params.get("namespace")


class DescribeClusterNamespacesRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")


class DescribeClusterNamespacesResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.namespaces = None
        self.truncated = None
        self.namespacesAvailable = None
        self.allNamespacesGrantable = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        if params.get("namespaces") is not None:
            self.namespaces = []
            for item in params.get("namespaces"):
                obj = ClusterNamespaceInfo(item)
                self.namespaces.append(obj)
        self.truncated = params.get("truncated")
        self.namespacesAvailable = params.get("namespacesAvailable")
        self.allNamespacesGrantable = params.get("allNamespacesGrantable")


class ClusterNamespaceInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.name = None
        self.phase = None

    def _deserialize(self, params):
        self.name = params.get("name")
        self.phase = params.get("phase")


class DescribeClusterUserPermissionsRequest(AbstractModel):
    def __init__(self):
        self.userId = None
        self.clusterId = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.userId = params.get("userId")
        self.clusterId = params.get("clusterId")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeClusterUserPermissionsResponse(AbstractModel):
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
                obj = ClusterUserPermissionInfo(item)
                self.dataSet.append(obj)


class ClusterUserPermissionInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.bindingId = None
        self.userId = None
        self.userName = None
        self.email = None
        self.clusterId = None
        self.clusterName = None
        self.namespace = None
        self.roleId = None
        self.roleKind = None
        self.custom = None
        self.roleName = None
        self.bindingStatus = None
        self.failCode = None
        self.createTime = None

    def _deserialize(self, params):
        self.bindingId = params.get("bindingId")
        self.userId = params.get("userId")
        self.userName = params.get("userName")
        self.email = params.get("email")
        self.clusterId = params.get("clusterId")
        self.clusterName = params.get("clusterName")
        self.namespace = params.get("namespace")
        self.roleId = params.get("roleId")
        self.roleKind = params.get("roleKind")
        self.custom = params.get("custom")
        self.roleName = params.get("roleName")
        self.bindingStatus = params.get("bindingStatus")
        self.failCode = params.get("failCode")
        self.createTime = params.get("createTime")


class DescribeClusterUsersRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.userId = None
        self.keyword = None
        self.pageSize = None
        self.pageNum = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.userId = params.get("userId")
        self.keyword = params.get("keyword")
        self.pageSize = params.get("pageSize")
        self.pageNum = params.get("pageNum")


class DescribeClusterUsersResponse(AbstractModel):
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
                obj = AuthorizedUserInfo(item)
                self.dataSet.append(obj)


class AuthorizedUserInfo(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.userId = None
        self.userName = None
        self.email = None
        self.permissionCount = None
        self.clusterCount = None
        self.lastGrantTime = None

    def _deserialize(self, params):
        self.userId = params.get("userId")
        self.userName = params.get("userName")
        self.email = params.get("email")
        self.permissionCount = params.get("permissionCount")
        self.clusterCount = params.get("clusterCount")
        self.lastGrantTime = params.get("lastGrantTime")


class GrantClusterPermissionsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.userIds = None
        self.permissions = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.userIds = params.get("userIds")
        if params.get("permissions") is not None:
            self.permissions = []
            for item in params.get("permissions"):
                obj = GrantPermissionItem(item)
                self.permissions.append(obj)


class GrantPermissionItem(AbstractModel):
    def __init__(self, params=None):
        if params is None:
            params = {}
        if len(params) > 0:
            self._deserialize(params)
            return
        self.namespace = None
        self.roleId = None
        self.roleKind = None

    def _deserialize(self, params):
        self.namespace = params.get("namespace")
        self.roleId = params.get("roleId")
        self.roleKind = params.get("roleKind")


class GrantClusterPermissionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")


class RevokeClusterPermissionsRequest(AbstractModel):
    def __init__(self):
        self.clusterId = None
        self.bindingIds = None

    def _deserialize(self, params):
        self.clusterId = params.get("clusterId")
        self.bindingIds = params.get("bindingIds")


class RevokeClusterPermissionsResponse(AbstractModel):
    def __init__(self):
        self.requestId = None
        self.taskId = None

    def _deserialize(self, params):
        self.requestId = params.get("requestId")
        self.taskId = params.get("taskId")


