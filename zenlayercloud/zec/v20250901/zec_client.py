#  Zenlayer.com Inc.
#  Copyright (c) 2014-2024 All Rights Reserved.
from zenlayercloud.zec.v20250901 import models
from zenlayercloud.common.abstract_client import AbstractClient


class ZecClient(AbstractClient):
    _api_version = "2025-09-01"
    _service = "zec"

    def DescribeZones(self, request):
        """
        查询可用区信息。包括名称，所属的节点等。
        """
        response = self._api_call("DescribeZones", request)
        model = models.DescribeZonesResponse()
        model._deserialize(response)
        return model

    def DescribeRegions(self, request):
        """
        查询节点信息。包括名称、所属的行政区划等。
        """
        response = self._api_call("DescribeRegions", request)
        model = models.DescribeRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeZoneInstanceConfigInfos(self, request):
        """
        查询可用区售卖的机型规格及价格信息。
        """
        response = self._api_call("DescribeZoneInstanceConfigInfos", request)
        model = models.DescribeZoneInstanceConfigInfosResponse()
        model._deserialize(response)
        return model

    def DescribeVmInventoryCapacity(self, request):
        """
        查询各节点VM库存容量级别信息。
        """
        response = self._api_call("DescribeVmInventoryCapacity", request)
        model = models.DescribeVmInventoryCapacityResponse()
        model._deserialize(response)
        return model

    def DescribeTimeZones(self, request):
        """
        查询创建实例时可选的时区列表。
        """
        response = self._api_call("DescribeTimeZones", request)
        model = models.DescribeTimeZonesResponse()
        model._deserialize(response)
        return model

    def InquiryPriceCreateInstance(self, request):
        """
        查询创建虚拟机实例的价格。
        """
        response = self._api_call("InquiryPriceCreateInstance", request)
        model = models.InquiryPriceCreateInstanceResponse()
        model._deserialize(response)
        return model

    def CreateZecInstances(self, request):
        """
        创建一台或多台虚拟机实例。
        """
        response = self._api_call("CreateZecInstances", request)
        model = models.CreateZecInstancesResponse()
        model._deserialize(response)
        return model

    def DescribeInstances(self, request):
        """
        查询一台或多台虚拟机实例的信息。用户可以根据实例ID、实例名称等条件来查询实例的详细信息。
        """
        response = self._api_call("DescribeInstances", request)
        model = models.DescribeInstancesResponse()
        model._deserialize(response)
        return model

    def DescribeInstancesStatus(self, request):
        """
        批量查询一个或多个弹性计算实例的当前运行状态，支持按实例ID列表和资源组筛选，支持分页查询。
        """
        response = self._api_call("DescribeInstancesStatus", request)
        model = models.DescribeInstancesStatusResponse()
        model._deserialize(response)
        return model

    def ModifyInstancesAttribute(self, request):
        """
        修改实例属性（名称）。
        """
        response = self._api_call("ModifyInstancesAttribute", request)
        model = models.ModifyInstancesAttributeResponse()
        model._deserialize(response)
        return model

    def StartInstances(self, request):
        """
        启动一台或多台虚拟机实例。
        """
        response = self._api_call("StartInstances", request)
        model = models.StartInstancesResponse()
        model._deserialize(response)
        return model

    def StopInstances(self, request):
        """
        关闭一台或多台虚拟机实例。
        """
        response = self._api_call("StopInstances", request)
        model = models.StopInstancesResponse()
        model._deserialize(response)
        return model

    def RebootInstances(self, request):
        """
        重启虚拟机实例。
        """
        response = self._api_call("RebootInstances", request)
        model = models.RebootInstancesResponse()
        model._deserialize(response)
        return model

    def ResetInstancePassword(self, request):
        """
        重置一台虚拟机实例密码。
        """
        response = self._api_call("ResetInstancePassword", request)
        model = models.ResetInstancePasswordResponse()
        model._deserialize(response)
        return model

    def ResetInstance(self, request):
        """
        重装一台虚拟机实例操作系统。
        """
        response = self._api_call("ResetInstance", request)
        model = models.ResetInstanceResponse()
        model._deserialize(response)
        return model

    def ResetInstances(self, request):
        """
        对一批弹性计算实例执行操作系统重装，可重新指定镜像、登录方式（密码或密钥对）、时区及实例名称。
        """
        response = self._api_call("ResetInstances", request)
        model = models.ResetInstancesResponse()
        model._deserialize(response)
        return model

    def StartIpForward(self, request):
        """
        为指定弹性计算实例开启IP转发，开启后该实例可作为路由器或网关转发来自其他资源的网络流量。
        """
        response = self._api_call("StartIpForward", request)
        model = models.StartIpForwardResponse()
        model._deserialize(response)
        return model

    def StopIpForward(self, request):
        """
        为指定弹性计算实例关闭IP转发功能，关闭后该实例将不再转发非本机目的地的网络流量。
        """
        response = self._api_call("StopIpForward", request)
        model = models.StopIpForwardResponse()
        model._deserialize(response)
        return model

    def StartAgentMonitor(self, request):
        """
        为指定弹性计算实例开启QEMU Guest Agent（QGA）监控数据采集，开启后可通过监控接口获取实例内部性能指标数据。
        """
        response = self._api_call("StartAgentMonitor", request)
        model = models.StartAgentMonitorResponse()
        model._deserialize(response)
        return model

    def StopAgentMonitor(self, request):
        """
        为指定弹性计算实例关闭QEMU Guest Agent（QGA）监控数据采集功能，关闭后将无法通过监控接口获取实例内部性能数据。
        """
        response = self._api_call("StopAgentMonitor", request)
        model = models.StopAgentMonitorResponse()
        model._deserialize(response)
        return model

    def ModifyInstanceType(self, request):
        """
        将指定弹性计算实例的规格变更为目标规格。
        """
        response = self._api_call("ModifyInstanceType", request)
        model = models.ModifyInstanceTypeResponse()
        model._deserialize(response)
        return model

    def ChangeNicNetworkType(self, request):
        """
        更改实例的网卡模式。
        """
        response = self._api_call("ChangeNicNetworkType", request)
        model = models.ChangeNicNetworkTypeResponse()
        model._deserialize(response)
        return model

    def ReleaseInstances(self, request):
        """
        销毁一台或多台虚拟机实例。
        """
        response = self._api_call("ReleaseInstances", request)
        model = models.ReleaseInstancesResponse()
        model._deserialize(response)
        return model

    def DescribeVncUrl(self, request):
        """
        查询指定实例的VNC登录地址。
        """
        response = self._api_call("DescribeVncUrl", request)
        model = models.DescribeVncUrlResponse()
        model._deserialize(response)
        return model

    def DescribeInstanceMonitorData(self, request):
        """
        查询一段时间的实例的监控指标数据。包括CPU、内存等相关指标数据。
        """
        response = self._api_call("DescribeInstanceMonitorData", request)
        model = models.DescribeInstanceMonitorDataResponse()
        model._deserialize(response)
        return model

    def InquiryPriceModifyInstanceType(self, request):
        """
        查询变更实例规格后的价格，同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceModifyInstanceType", request)
        model = models.InquiryPriceModifyInstanceTypeResponse()
        model._deserialize(response)
        return model

    def DescribeZoneGpuInstanceConfigInfos(self, request):
        """
        查询可用区售卖的GPU规格信息。
        """
        response = self._api_call("DescribeZoneGpuInstanceConfigInfos", request)
        model = models.DescribeZoneGpuInstanceConfigInfosResponse()
        model._deserialize(response)
        return model

    def DescribeZoneAcceleratorConfigInfos(self, request):
        """
        查询可用区售卖的加速卡规格及价格信息。
        """
        response = self._api_call("DescribeZoneAcceleratorConfigInfos", request)
        model = models.DescribeZoneAcceleratorConfigInfosResponse()
        model._deserialize(response)
        return model

    def DescribeInstanceTypeNetworkLimits(self, request):
        """
        查询实例规格最多可绑定的网卡数量，以及每块网卡最多可分配的内网 IPv4 地址数量。
        """
        response = self._api_call("DescribeInstanceTypeNetworkLimits", request)
        model = models.DescribeInstanceTypeNetworkLimitsResponse()
        model._deserialize(response)
        return model

    def DescribeImages(self, request):
        """
        查询某节点支持的镜像列表。
        """
        response = self._api_call("DescribeImages", request)
        model = models.DescribeImagesResponse()
        model._deserialize(response)
        return model

    def CreateImage(self, request):
        """
        用实例创建自定义镜像。
        """
        response = self._api_call("CreateImage", request)
        model = models.CreateImageResponse()
        model._deserialize(response)
        return model

    def DescribeCustomImages(self, request):
        """
        查询当前账号下的自定义镜像列表。
        """
        response = self._api_call("DescribeCustomImages", request)
        model = models.DescribeCustomImagesResponse()
        model._deserialize(response)
        return model

    def ModifyImagesAttributes(self, request):
        """
        修改自定义镜像属性。
        """
        response = self._api_call("ModifyImagesAttributes", request)
        model = models.ModifyImagesAttributesResponse()
        model._deserialize(response)
        return model

    def DeleteImages(self, request):
        """
        删除一个或多个镜像。
        """
        response = self._api_call("DeleteImages", request)
        model = models.DeleteImagesResponse()
        model._deserialize(response)
        return model

    def CopyImage(self, request):
        """
        将自定义镜像复制到指定区域列表。
        """
        response = self._api_call("CopyImage", request)
        model = models.CopyImageResponse()
        model._deserialize(response)
        return model

    def DeleteImageCopy(self, request):
        """
        删除镜像在指定区域的副本。
        """
        response = self._api_call("DeleteImageCopy", request)
        model = models.DeleteImageCopyResponse()
        model._deserialize(response)
        return model

    def DescribeImageCopyProgress(self, request):
        """
        查询自定义镜像在各个目标区域的复制进度。
        """
        response = self._api_call("DescribeImageCopyProgress", request)
        model = models.DescribeImageCopyProgressResponse()
        model._deserialize(response)
        return model

    def ImportImage(self, request):
        """
        通过镜像文件下载链接导入自定义镜像，导入完成后自动分发到指定节点。
        """
        response = self._api_call("ImportImage", request)
        model = models.ImportImageResponse()
        model._deserialize(response)
        return model

    def DescribeDiskRegions(self, request):
        """
        查询支持售卖云硬盘的节点列表。
        """
        response = self._api_call("DescribeDiskRegions", request)
        model = models.DescribeDiskRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeDiskCategory(self, request):
        """
        查询指定可用区支持售卖的云硬盘类型。
        """
        response = self._api_call("DescribeDiskCategory", request)
        model = models.DescribeDiskCategoryResponse()
        model._deserialize(response)
        return model

    def InquiryPriceCreateDisks(self, request):
        """
        创建一块或多块云硬盘的询价。
        """
        response = self._api_call("InquiryPriceCreateDisks", request)
        model = models.InquiryPriceCreateDisksResponse()
        model._deserialize(response)
        return model

    def DescribeDisks(self, request):
        """
        查询云盘的列表信息。
        """
        response = self._api_call("DescribeDisks", request)
        model = models.DescribeDisksResponse()
        model._deserialize(response)
        return model

    def CreateDisks(self, request):
        """
        创建一个或多个云硬盘。
        """
        response = self._api_call("CreateDisks", request)
        model = models.CreateDisksResponse()
        model._deserialize(response)
        return model

    def AttachDisks(self, request):
        """
        将一块或多块云硬盘挂载到指定实例上。
        """
        response = self._api_call("AttachDisks", request)
        model = models.AttachDisksResponse()
        model._deserialize(response)
        return model

    def DetachDisks(self, request):
        """
        将云硬盘从主机实例上卸载。
        """
        response = self._api_call("DetachDisks", request)
        model = models.DetachDisksResponse()
        model._deserialize(response)
        return model

    def ModifyDisksAttributes(self, request):
        """
        修改一块或多块云硬盘属性。当前接口只支持修改名称。
        """
        response = self._api_call("ModifyDisksAttributes", request)
        model = models.ModifyDisksAttributesResponse()
        model._deserialize(response)
        return model

    def ResizeDisk(self, request):
        """
        将一个云硬盘扩容到指定大小。
        """
        response = self._api_call("ResizeDisk", request)
        model = models.ResizeDiskResponse()
        model._deserialize(response)
        return model

    def ReleaseDisk(self, request):
        """
        释放一块云硬盘。
        """
        response = self._api_call("ReleaseDisk", request)
        model = models.ReleaseDiskResponse()
        model._deserialize(response)
        return model

    def RenewDisk(self, request):
        """
        恢复处于回收状态的云硬盘，使其重新可用。仅可恢复保留期内的已删除云硬盘，超出保留期后资源将被彻底销毁。
        """
        response = self._api_call("RenewDisk", request)
        model = models.RenewDiskResponse()
        model._deserialize(response)
        return model

    def ModifyDisksResourceGroup(self, request):
        """
        修改云硬盘所属的资源组。
        """
        response = self._api_call("ModifyDisksResourceGroup", request)
        model = models.ModifyDisksResourceGroupResponse()
        model._deserialize(response)
        return model

    def DescribeDiskMonitorData(self, request):
        """
        查询一段时间的云硬盘的监控指标数据。
        """
        response = self._api_call("DescribeDiskMonitorData", request)
        model = models.DescribeDiskMonitorDataResponse()
        model._deserialize(response)
        return model

    def InquiryPriceResizeDisk(self, request):
        """
        查询云硬盘扩容后的新价格。同时通过previousPrices返回扩容前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceResizeDisk", request)
        model = models.InquiryPriceResizeDiskResponse()
        model._deserialize(response)
        return model

    def DescribeLocalDiskSpecs(self, request):
        """
        查询指定可用区可售的本地盘规格。本地盘只能在创建实例时购买，按固定容量档位售卖。
        """
        response = self._api_call("DescribeLocalDiskSpecs", request)
        model = models.DescribeLocalDiskSpecsResponse()
        model._deserialize(response)
        return model

    def DescribeSnapshots(self, request):
        """
        查询快照的详细信息。
        """
        response = self._api_call("DescribeSnapshots", request)
        model = models.DescribeSnapshotsResponse()
        model._deserialize(response)
        return model

    def CreateSnapshot(self, request):
        """
        对指定云盘创建快照。
        """
        response = self._api_call("CreateSnapshot", request)
        model = models.CreateSnapshotResponse()
        model._deserialize(response)
        return model

    def ModifySnapshotsAttribute(self, request):
        """
        修改指定快照的属性。
        """
        response = self._api_call("ModifySnapshotsAttribute", request)
        model = models.ModifySnapshotsAttributeResponse()
        model._deserialize(response)
        return model

    def ApplySnapshot(self, request):
        """
        将快照回滚到其所属的云硬盘。
        """
        response = self._api_call("ApplySnapshot", request)
        model = models.ApplySnapshotResponse()
        model._deserialize(response)
        return model

    def DeleteSnapshots(self, request):
        """
        删除指定快照集合。
        """
        response = self._api_call("DeleteSnapshots", request)
        model = models.DeleteSnapshotsResponse()
        model._deserialize(response)
        return model

    def CreateAutoSnapshotPolicy(self, request):
        """
        创建一个自动快照策略。
        """
        response = self._api_call("CreateAutoSnapshotPolicy", request)
        model = models.CreateAutoSnapshotPolicyResponse()
        model._deserialize(response)
        return model

    def DescribeAutoSnapshotPolicies(self, request):
        """
        查询自动快照策略的列表数据。
        """
        response = self._api_call("DescribeAutoSnapshotPolicies", request)
        model = models.DescribeAutoSnapshotPoliciesResponse()
        model._deserialize(response)
        return model

    def ApplyAutoSnapshotPolicy(self, request):
        """
        将一块或多块云硬盘添加到指定的自动快照策略。
        """
        response = self._api_call("ApplyAutoSnapshotPolicy", request)
        model = models.ApplyAutoSnapshotPolicyResponse()
        model._deserialize(response)
        return model

    def CancelAutoSnapshotPolicy(self, request):
        """
        将一块或多块云硬盘从指定的自动快照策略中移除。
        """
        response = self._api_call("CancelAutoSnapshotPolicy", request)
        model = models.CancelAutoSnapshotPolicyResponse()
        model._deserialize(response)
        return model

    def ModifyAutoSnapshotPolicy(self, request):
        """
        修改自动快照策略的基本信息。
        """
        response = self._api_call("ModifyAutoSnapshotPolicy", request)
        model = models.ModifyAutoSnapshotPolicyResponse()
        model._deserialize(response)
        return model

    def DeleteAutoSnapshotPolicies(self, request):
        """
        删除指定的自动快照策略。
        """
        response = self._api_call("DeleteAutoSnapshotPolicies", request)
        model = models.DeleteAutoSnapshotPoliciesResponse()
        model._deserialize(response)
        return model

    def DescribeNetworkInterfaceRegions(self, request):
        """
        查询支持创建网卡的节点列表。
        """
        response = self._api_call("DescribeNetworkInterfaceRegions", request)
        model = models.DescribeNetworkInterfaceRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeNetworkInterfaces(self, request):
        """
        查询一个或多个指定网卡的信息。用户可以根据网卡ID、网卡名称等信息搜索。
        """
        response = self._api_call("DescribeNetworkInterfaces", request)
        model = models.DescribeNetworkInterfacesResponse()
        model._deserialize(response)
        return model

    def ModifyNetworkInterfaceAttribute(self, request):
        """
        修改一张网卡的属性。
        """
        response = self._api_call("ModifyNetworkInterfaceAttribute", request)
        model = models.ModifyNetworkInterfaceAttributeResponse()
        model._deserialize(response)
        return model

    def ModifyNetworkInterfacesAttribute(self, request):
        """
        修改网卡的属性，目前只支持修改网卡的名称。
        """
        response = self._api_call("ModifyNetworkInterfacesAttribute", request)
        model = models.ModifyNetworkInterfacesAttributeResponse()
        model._deserialize(response)
        return model

    def CreateNetworkInterface(self, request):
        """
        创建一张辅助网卡。
        """
        response = self._api_call("CreateNetworkInterface", request)
        model = models.CreateNetworkInterfaceResponse()
        model._deserialize(response)
        return model

    def DeleteNetworkInterface(self, request):
        """
        删除一张辅助网卡。
        """
        response = self._api_call("DeleteNetworkInterface", request)
        model = models.DeleteNetworkInterfaceResponse()
        model._deserialize(response)
        return model

    def AttachNetworkInterface(self, request):
        """
        将一张网卡绑定到指定实例上。
        """
        response = self._api_call("AttachNetworkInterface", request)
        model = models.AttachNetworkInterfaceResponse()
        model._deserialize(response)
        return model

    def DetachNetworkInterface(self, request):
        """
        将一张网卡从实例上解绑。
        """
        response = self._api_call("DetachNetworkInterface", request)
        model = models.DetachNetworkInterfaceResponse()
        model._deserialize(response)
        return model

    def AssignNetworkInterfaceIpv4(self, request):
        """
        为指定网卡分配一个内网IPv4地址。
        """
        response = self._api_call("AssignNetworkInterfaceIpv4", request)
        model = models.AssignNetworkInterfaceIpv4Response()
        model._deserialize(response)
        return model

    def BatchAssignNetworkInterfaceIpv4(self, request):
        """
        将一张网卡额外添加内网IPv4地址。
        """
        response = self._api_call("BatchAssignNetworkInterfaceIpv4", request)
        model = models.BatchAssignNetworkInterfaceIpv4Response()
        model._deserialize(response)
        return model

    def UnassignNetworkInterfaceIpv4(self, request):
        """
        将网卡上的内网IPv4地址解绑。
        """
        response = self._api_call("UnassignNetworkInterfaceIpv4", request)
        model = models.UnassignNetworkInterfaceIpv4Response()
        model._deserialize(response)
        return model

    def DescribeNetworkInterfaceMonitorData(self, request):
        """
        查询一段时间内的网卡监控指标数据。包含带宽、包量、丢包、错误包等指标。
        """
        response = self._api_call("DescribeNetworkInterfaceMonitorData", request)
        model = models.DescribeNetworkInterfaceMonitorDataResponse()
        model._deserialize(response)
        return model

    def ReplaceNetworkInterfacePrimaryIpv4(self, request):
        """
        变更网卡当前的主内网IPv4地址。
        """
        response = self._api_call("ReplaceNetworkInterfacePrimaryIpv4", request)
        model = models.ReplaceNetworkInterfacePrimaryIpv4Response()
        model._deserialize(response)
        return model

    def CreateNetworkInterfacePermission(self, request):
        """
        授权其他账号把一张网卡绑定到它自己的实例上。
        """
        response = self._api_call("CreateNetworkInterfacePermission", request)
        model = models.CreateNetworkInterfacePermissionResponse()
        model._deserialize(response)
        return model

    def DescribeNetworkInterfacePermissions(self, request):
        """
        查询网卡授权给其他账号的记录。
        """
        response = self._api_call("DescribeNetworkInterfacePermissions", request)
        model = models.DescribeNetworkInterfacePermissionsResponse()
        model._deserialize(response)
        return model

    def DeleteNetworkInterfacePermission(self, request):
        """
        删除一条网卡授权。
        """
        response = self._api_call("DeleteNetworkInterfacePermission", request)
        model = models.DeleteNetworkInterfacePermissionResponse()
        model._deserialize(response)
        return model

    def DescribePools(self, request):
        """
        查询账户下的公网IP池信息，支持按IP池ID、地域或名称进行筛选，支持分页查询。
        """
        response = self._api_call("DescribePools", request)
        model = models.DescribePoolsResponse()
        model._deserialize(response)
        return model

    def DescribeCidrRegions(self, request):
        """
        查询支持售卖CIDR的节点信息。
        """
        response = self._api_call("DescribeCidrRegions", request)
        model = models.DescribeCidrRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeCidrPrice(self, request):
        """
        查询创建IPv4 CIDR地址块的价格。
        """
        response = self._api_call("DescribeCidrPrice", request)
        model = models.DescribeCidrPriceResponse()
        model._deserialize(response)
        return model

    def DescribeCidrs(self, request):
        """
        查询一个或多个IPv4 CIDR地址块的详细信息。
        """
        response = self._api_call("DescribeCidrs", request)
        model = models.DescribeCidrsResponse()
        model._deserialize(response)
        return model

    def CreateCidr(self, request):
        """
        创建IPv4 CIDR地址段。
        """
        response = self._api_call("CreateCidr", request)
        model = models.CreateCidrResponse()
        model._deserialize(response)
        return model

    def ModifyCidrAttribute(self, request):
        """
        修改IPv4 CIDR地址段的属性。目前只能修改名称。
        """
        response = self._api_call("ModifyCidrAttribute", request)
        model = models.ModifyCidrAttributeResponse()
        model._deserialize(response)
        return model

    def DeleteCidr(self, request):
        """
        删除IPv4 CIDR地址段。
        """
        response = self._api_call("DeleteCidr", request)
        model = models.DeleteCidrResponse()
        model._deserialize(response)
        return model

    def DeleteCidrs(self, request):
        """
        删除一个或多个IPv4 CIDR地址块。
        """
        response = self._api_call("DeleteCidrs", request)
        model = models.DeleteCidrsResponse()
        model._deserialize(response)
        return model

    def RenewIpv6Cidr(self, request):
        """
        恢复处于回收状态的IPv6 CIDR地址段，使其重新可用。
        """
        response = self._api_call("RenewIpv6Cidr", request)
        model = models.RenewIpv6CidrResponse()
        model._deserialize(response)
        return model

    def DescribeIpv6Cidrs(self, request):
        """
        查询账户下的IPv6 CIDR地址块信息，支持按CIDR ID、地域、名称、地址段筛选，支持标签过滤和分页查询。
        """
        response = self._api_call("DescribeIpv6Cidrs", request)
        model = models.DescribeIpv6CidrsResponse()
        model._deserialize(response)
        return model

    def DeleteIpv6Cidr(self, request):
        """
        删除指定的IPv6 CIDR地址块。
        """
        response = self._api_call("DeleteIpv6Cidr", request)
        model = models.DeleteIpv6CidrResponse()
        model._deserialize(response)
        return model

    def RenewCidr(self, request):
        """
        恢复处于回收状态的IPv4 CIDR地址段，使其重新可用。
        """
        response = self._api_call("RenewCidr", request)
        model = models.RenewCidrResponse()
        model._deserialize(response)
        return model

    def CreateByoip(self, request):
        """
        提交自带IP段（BYOIP）创建CIDR。返回RPKI校验失败列表。
        """
        response = self._api_call("CreateByoip", request)
        model = models.CreateByoipResponse()
        model._deserialize(response)
        return model

    def DescribeByoipRegions(self, request):
        """
        返回支持售卖BYOIP的区域及对应网段、网络类型等信息。
        """
        response = self._api_call("DescribeByoipRegions", request)
        model = models.DescribeByoipRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeByoipPrice(self, request):
        """
        根据宣告IP段、区域、线路类型等查询BYOIP价格。
        """
        response = self._api_call("DescribeByoipPrice", request)
        model = models.DescribeByoipPriceResponse()
        model._deserialize(response)
        return model

    def DescribeIpv6CidrPrice(self, request):
        """
        查询指定掩码和数量的IPv6 CIDR地址块价格。
        """
        response = self._api_call("DescribeIpv6CidrPrice", request)
        model = models.DescribeIpv6CidrPriceResponse()
        model._deserialize(response)
        return model

    def ModifyIpv6CidrAttribute(self, request):
        """
        修改IPv6 CIDR地址段的属性。 目前只能修改名称。
        """
        response = self._api_call("ModifyIpv6CidrAttribute", request)
        model = models.ModifyIpv6CidrAttributeResponse()
        model._deserialize(response)
        return model

    def CreateIpv6Cidr(self, request):
        """
        购买指定掩码和数量的IPv6 CIDR地址段。
        """
        response = self._api_call("CreateIpv6Cidr", request)
        model = models.CreateIpv6CidrResponse()
        model._deserialize(response)
        return model

    def DescribeIpv6CidrNetmasks(self, request):
        """
        查询指定节点当前可售的IPv6 CIDR掩码档位、库存与单价。
        """
        response = self._api_call("DescribeIpv6CidrNetmasks", request)
        model = models.DescribeIpv6CidrNetmasksResponse()
        model._deserialize(response)
        return model

    def DescribeIpv6CidrRegions(self, request):
        """
        查询支持售卖IPv6 CIDR地址块的节点信息。
        """
        response = self._api_call("DescribeIpv6CidrRegions", request)
        model = models.DescribeIpv6CidrRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeByoipRegionAvailability(self, request):
        """
        查询各区域各线路的BYOIP支持状态，包括已支持、计划支持和暂不支持。
        """
        response = self._api_call("DescribeByoipRegionAvailability", request)
        model = models.DescribeByoipRegionAvailabilityResponse()
        model._deserialize(response)
        return model

    def WithdrawCidrAdvertisement(self, request):
        """
        撤销BYOIP IPv4 CIDR地址块在所在地域的宣告。
        """
        response = self._api_call("WithdrawCidrAdvertisement", request)
        model = models.WithdrawCidrAdvertisementResponse()
        model._deserialize(response)
        return model

    def ResumeCidrAdvertisement(self, request):
        """
        恢复BYOIP IPv4 CIDR地址块在所在地域的宣告。
        """
        response = self._api_call("ResumeCidrAdvertisement", request)
        model = models.ResumeCidrAdvertisementResponse()
        model._deserialize(response)
        return model

    def WithdrawIpv6CidrAdvertisement(self, request):
        """
        撤销BYOIP IPv6 CIDR地址块在所在地域的宣告。
        """
        response = self._api_call("WithdrawIpv6CidrAdvertisement", request)
        model = models.WithdrawIpv6CidrAdvertisementResponse()
        model._deserialize(response)
        return model

    def ResumeIpv6CidrAdvertisement(self, request):
        """
        恢复BYOIP IPv6 CIDR地址块在所在地域的宣告。
        """
        response = self._api_call("ResumeIpv6CidrAdvertisement", request)
        model = models.ResumeIpv6CidrAdvertisementResponse()
        model._deserialize(response)
        return model

    def DescribeEipNetworkLineTypes(self, request):
        """
        查询EIP支持的IP线路类型列表，可按节点过滤。
        """
        response = self._api_call("DescribeEipNetworkLineTypes", request)
        model = models.DescribeEipNetworkLineTypesResponse()
        model._deserialize(response)
        return model

    def DescribeEipRegions(self, request):
        """
        查询支持售卖EIP的区域信息。
        """
        response = self._api_call("DescribeEipRegions", request)
        model = models.DescribeEipRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeEipInternetChargeTypes(self, request):
        """
        查询EIP支持的网络计费模式。
        """
        response = self._api_call("DescribeEipInternetChargeTypes", request)
        model = models.DescribeEipInternetChargeTypesResponse()
        model._deserialize(response)
        return model

    def DescribeEipRemoteRegions(self, request):
        """
        查询EIP支持的远程指向的节点信息。
        """
        response = self._api_call("DescribeEipRemoteRegions", request)
        model = models.DescribeEipRemoteRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeEipPrice(self, request):
        """
        查询创建弹性公网IP的价格。
        """
        response = self._api_call("DescribeEipPrice", request)
        model = models.DescribeEipPriceResponse()
        model._deserialize(response)
        return model

    def DescribeEips(self, request):
        """
        指定条件查询已创建的弹性IPv4的信息。用户可以根据ID、名称等信息来搜索。
        """
        response = self._api_call("DescribeEips", request)
        model = models.DescribeEipsResponse()
        model._deserialize(response)
        return model

    def CreateEips(self, request):
        """
        创建弹性公网IP。
        """
        response = self._api_call("CreateEips", request)
        model = models.CreateEipsResponse()
        model._deserialize(response)
        return model

    def ModifyEipAttribute(self, request):
        """
        修改弹性公网IP属性。目前该接口支持修改名称。
        """
        response = self._api_call("ModifyEipAttribute", request)
        model = models.ModifyEipAttributeResponse()
        model._deserialize(response)
        return model

    def AvailableLanIp(self, request):
        """
        查询可与指定弹性公网IP（EIP）进行绑定的弹性网卡（vNIC）及其内网IPv4地址列表。
        """
        response = self._api_call("AvailableLanIp", request)
        model = models.AvailableLanIpResponse()
        model._deserialize(response)
        return model

    def AssociateEipAddress(self, request):
        """
        批量将弹性公网IP（EIP）绑定到同地域的云产品实例上。
        """
        response = self._api_call("AssociateEipAddress", request)
        model = models.AssociateEipAddressResponse()
        model._deserialize(response)
        return model

    def UnassociateEipAddress(self, request):
        """
        将弹性公网IP（EIP）从绑定的云产品上解绑。
        """
        response = self._api_call("UnassociateEipAddress", request)
        model = models.UnassociateEipAddressResponse()
        model._deserialize(response)
        return model

    def ReplaceEipAddress(self, request):
        """
        替换一个或者多个弹性公网IP地址。
        """
        response = self._api_call("ReplaceEipAddress", request)
        model = models.ReplaceEipAddressResponse()
        model._deserialize(response)
        return model

    def ChangeEipInternetChargeType(self, request):
        """
        变更弹性公网IP的网络计费模式。
        """
        response = self._api_call("ChangeEipInternetChargeType", request)
        model = models.ChangeEipInternetChargeTypeResponse()
        model._deserialize(response)
        return model

    def ModifyEipBandwidth(self, request):
        """
        调整弹性公网IP的带宽限速。
        """
        response = self._api_call("ModifyEipBandwidth", request)
        model = models.ModifyEipBandwidthResponse()
        model._deserialize(response)
        return model

    def ChangeEipBindType(self, request):
        """
        弹性公网IP（EIP）更换绑定模式。
        """
        response = self._api_call("ChangeEipBindType", request)
        model = models.ChangeEipBindTypeResponse()
        model._deserialize(response)
        return model

    def ConfigEipProbe(self, request):
        """
        弹性公网IP（EIP）探测配置。
        """
        response = self._api_call("ConfigEipProbe", request)
        model = models.ConfigEipProbeResponse()
        model._deserialize(response)
        return model

    def ConfigEipEgressIp(self, request):
        """
        将绑定在网卡上的指定弹性公网IP设置为该网卡的出口IP。
        """
        response = self._api_call("ConfigEipEgressIp", request)
        model = models.ConfigEipEgressIpResponse()
        model._deserialize(response)
        return model

    def DeleteEip(self, request):
        """
        删除指定的弹性公网IP。
        """
        response = self._api_call("DeleteEip", request)
        model = models.DeleteEipResponse()
        model._deserialize(response)
        return model

    def RenewEip(self, request):
        """
        恢复处于回收状态的弹性公网IP，使其重新可用。
        """
        response = self._api_call("RenewEip", request)
        model = models.RenewEipResponse()
        model._deserialize(response)
        return model

    def DescribeEipTraffic(self, request):
        """
        查询指定弹性公网IP在指定时间段内的流量监控数据，支持按统计粒度（step）聚合，可按出口公网IP过滤。
        """
        response = self._api_call("DescribeEipTraffic", request)
        model = models.DescribeEipTrafficResponse()
        model._deserialize(response)
        return model

    def DescribeEipMonitorData(self, request):
        """
        查询一段时间的弹性公网IP监控指标数据。
        """
        response = self._api_call("DescribeEipMonitorData", request)
        model = models.DescribeEipMonitorDataResponse()
        model._deserialize(response)
        return model

    def ModifyEipBandwidthLimitMode(self, request):
        """
        修改指定弹性公网IP的带宽限速模式。
        """
        response = self._api_call("ModifyEipBandwidthLimitMode", request)
        model = models.ModifyEipBandwidthLimitModeResponse()
        model._deserialize(response)
        return model

    def InquiryPriceModifyEipBandwidth(self, request):
        """
        查询调整EIP带宽后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceModifyEipBandwidth", request)
        model = models.InquiryPriceModifyEipBandwidthResponse()
        model._deserialize(response)
        return model

    def InquiryPriceModifyEipFlowPackage(self, request):
        """
        查询调整EIP流量包后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceModifyEipFlowPackage", request)
        model = models.InquiryPriceModifyEipFlowPackageResponse()
        model._deserialize(response)
        return model

    def InquiryPriceChangeEipInternetChargeType(self, request):
        """
        查询变更EIP网络计费模式后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceChangeEipInternetChargeType", request)
        model = models.InquiryPriceChangeEipInternetChargeTypeResponse()
        model._deserialize(response)
        return model

    def ModifyEipTrafficPackage(self, request):
        """
        调整弹性公网IP流量包。
        """
        response = self._api_call("ModifyEipTrafficPackage", request)
        model = models.ModifyEipTrafficPackageResponse()
        model._deserialize(response)
        return model

    def ModifyEipBlockThreshold(self, request):
        """
        修改弹性公网IP（EIP）的自定义封堵阈值。
        """
        response = self._api_call("ModifyEipBlockThreshold", request)
        model = models.ModifyEipBlockThresholdResponse()
        model._deserialize(response)
        return model

    def DescribeEipConcurrentConnsMonitorData(self, request):
        """
        查询一段时间的弹性公网IP并发连接数（Concurrent Connections）监控数据；也可传实例ID，查询其名下所有EIP的聚合数据。
        """
        response = self._api_call("DescribeEipConcurrentConnsMonitorData", request)
        model = models.DescribeEipConcurrentConnsMonitorDataResponse()
        model._deserialize(response)
        return model

    def DescribeEipNewConnsMonitorData(self, request):
        """
        查询一段时间的弹性公网IP每秒新建连接数（CPS，All/In/Out）监控数据；也可传实例ID，查询其名下所有EIP的聚合数据。
        """
        response = self._api_call("DescribeEipNewConnsMonitorData", request)
        model = models.DescribeEipNewConnsMonitorDataResponse()
        model._deserialize(response)
        return model

    def ModifyEipsBlockThreshold(self, request):
        """
        批量修改多个弹性公网IP（EIP）的自定义封堵阈值，所有EIP使用同一组阈值。
        """
        response = self._api_call("ModifyEipsBlockThreshold", request)
        model = models.ModifyEipsBlockThresholdResponse()
        model._deserialize(response)
        return model

    def DescribeRoutes(self, request):
        """
        查询路由列表。用户可以根据ID、名称等信息来搜索Route信息。路由列表包括系统生成的以及用户创建的路由。
        """
        response = self._api_call("DescribeRoutes", request)
        model = models.DescribeRoutesResponse()
        model._deserialize(response)
        return model

    def CreateRoute(self, request):
        """
        创建一个自定义路由。
        """
        response = self._api_call("CreateRoute", request)
        model = models.CreateRouteResponse()
        model._deserialize(response)
        return model

    def ModifyRouteAttribute(self, request):
        """
        修改路由的基本信息，目前只允许修改路由的名称。
        """
        response = self._api_call("ModifyRouteAttribute", request)
        model = models.ModifyRouteAttributeResponse()
        model._deserialize(response)
        return model

    def DeleteRoute(self, request):
        """
        删除一条自定义路由。
        """
        response = self._api_call("DeleteRoute", request)
        model = models.DeleteRouteResponse()
        model._deserialize(response)
        return model

    def DescribeCrossRegionBandwidthRegions(self, request):
        """
        查询支持售卖VPC跨区域带宽的区域信息。
        """
        response = self._api_call("DescribeCrossRegionBandwidthRegions", request)
        model = models.DescribeCrossRegionBandwidthRegionsResponse()
        model._deserialize(response)
        return model

    def InquiryPriceCreateCrossRegionBandwidth(self, request):
        """
        查询创建VPC跨区域带宽的价格。
        """
        response = self._api_call("InquiryPriceCreateCrossRegionBandwidth", request)
        model = models.InquiryPriceCreateCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def CreateCrossRegionBandwidth(self, request):
        """
        创建VPC跨区域带宽。
        """
        response = self._api_call("CreateCrossRegionBandwidth", request)
        model = models.CreateCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def DescribeCrossRegionBandwidth(self, request):
        """
        查询VPC跨区域带宽列表。
        """
        response = self._api_call("DescribeCrossRegionBandwidth", request)
        model = models.DescribeCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def InquiryPriceModifyCrossRegionBandwidth(self, request):
        """
        查询调整VPC跨区域带宽后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceModifyCrossRegionBandwidth", request)
        model = models.InquiryPriceModifyCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def ModifyCrossRegionBandwidthAttribute(self, request):
        """
        修改VPC跨区域带宽属性（名称）。
        """
        response = self._api_call("ModifyCrossRegionBandwidthAttribute", request)
        model = models.ModifyCrossRegionBandwidthAttributeResponse()
        model._deserialize(response)
        return model

    def ModifyCrossRegionBandwidth(self, request):
        """
        调整VPC跨区域带宽。
        """
        response = self._api_call("ModifyCrossRegionBandwidth", request)
        model = models.ModifyCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def DeleteCrossRegionBandwidth(self, request):
        """
        删除VPC跨区域带宽。
        """
        response = self._api_call("DeleteCrossRegionBandwidth", request)
        model = models.DeleteCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def RenewCrossRegionBandwidth(self, request):
        """
        恢复VPC跨区域带宽。
        """
        response = self._api_call("RenewCrossRegionBandwidth", request)
        model = models.RenewCrossRegionBandwidthResponse()
        model._deserialize(response)
        return model

    def DescribeCrossRegionBandwidthMonitorData(self, request):
        """
        查询VPC跨区域带宽监控指标数据。
        """
        response = self._api_call("DescribeCrossRegionBandwidthMonitorData", request)
        model = models.DescribeCrossRegionBandwidthMonitorDataResponse()
        model._deserialize(response)
        return model

    def DescribeDhcpOptionsSets(self, request):
        """
        查询已创建的DHCP选项集列表。
        """
        response = self._api_call("DescribeDhcpOptionsSets", request)
        model = models.DescribeDhcpOptionsSetsResponse()
        model._deserialize(response)
        return model

    def CreateDhcpOptionsSet(self, request):
        """
        创建DHCP选项集。
        """
        response = self._api_call("CreateDhcpOptionsSet", request)
        model = models.CreateDhcpOptionsSetResponse()
        model._deserialize(response)
        return model

    def ModifyDhcpOptionsSetAttributes(self, request):
        """
        修改DHCP选项集配置信息。
        """
        response = self._api_call("ModifyDhcpOptionsSetAttributes", request)
        model = models.ModifyDhcpOptionsSetAttributesResponse()
        model._deserialize(response)
        return model

    def AttachDhcpOptionsSetToSubnet(self, request):
        """
        将DHCP选项集关联到一个或多个子网。
        """
        response = self._api_call("AttachDhcpOptionsSetToSubnet", request)
        model = models.AttachDhcpOptionsSetToSubnetResponse()
        model._deserialize(response)
        return model

    def DetachDhcpOptionsSetFromSubnet(self, request):
        """
        将DHCP选项集与一个或多个子网取消关联。
        """
        response = self._api_call("DetachDhcpOptionsSetFromSubnet", request)
        model = models.DetachDhcpOptionsSetFromSubnetResponse()
        model._deserialize(response)
        return model

    def DeleteDhcpOptionsSet(self, request):
        """
        删除DHCP选项集。
        """
        response = self._api_call("DeleteDhcpOptionsSet", request)
        model = models.DeleteDhcpOptionsSetResponse()
        model._deserialize(response)
        return model

    def CreateBorderGateway(self, request):
        """
        在某节点为VPC创建一个边界网关。
        """
        response = self._api_call("CreateBorderGateway", request)
        model = models.CreateBorderGatewayResponse()
        model._deserialize(response)
        return model

    def DescribeBorderGateways(self, request):
        """
        查询边界网关列表。
        """
        response = self._api_call("DescribeBorderGateways", request)
        model = models.DescribeBorderGatewaysResponse()
        model._deserialize(response)
        return model

    def ModifyBorderGatewayAsn(self, request):
        """
        修改边界网关的ASN。
        """
        response = self._api_call("ModifyBorderGatewayAsn", request)
        model = models.ModifyBorderGatewayAsnResponse()
        model._deserialize(response)
        return model

    def ModifyBorderGatewaysAttribute(self, request):
        """
        修改边界网关的属性，包括名称，路由级别，子网宣告控制等。
        """
        response = self._api_call("ModifyBorderGatewaysAttribute", request)
        model = models.ModifyBorderGatewaysAttributeResponse()
        model._deserialize(response)
        return model

    def DescribeAvailableNats(self, request):
        """
        查询可绑定边界网关的NAT网关列表。
        """
        response = self._api_call("DescribeAvailableNats", request)
        model = models.DescribeAvailableNatsResponse()
        model._deserialize(response)
        return model

    def AssignBorderGateway(self, request):
        """
        将NAT网关绑定到指定边界网关。
        """
        response = self._api_call("AssignBorderGateway", request)
        model = models.AssignBorderGatewayResponse()
        model._deserialize(response)
        return model

    def UnassignBorderGateway(self, request):
        """
        解除指定边界网关（ZBG）与NAT网关的绑定关系，解绑后边界网关将不再为该NAT网关广播路由。
        """
        response = self._api_call("UnassignBorderGateway", request)
        model = models.UnassignBorderGatewayResponse()
        model._deserialize(response)
        return model

    def AssignBorderGatewayRoute(self, request):
        """
        将自定义路由绑定到指定边界网关，即把该路由发布到边界网关。
        """
        response = self._api_call("AssignBorderGatewayRoute", request)
        model = models.AssignBorderGatewayRouteResponse()
        model._deserialize(response)
        return model

    def UnassignBorderGatewayRoute(self, request):
        """
        从边界网关的路由宣告中移除指定的自定义路由。
        """
        response = self._api_call("UnassignBorderGatewayRoute", request)
        model = models.UnassignBorderGatewayRouteResponse()
        model._deserialize(response)
        return model

    def DeleteBorderGateway(self, request):
        """
        删除一个指定的边界网关。
        """
        response = self._api_call("DeleteBorderGateway", request)
        model = models.DeleteBorderGatewayResponse()
        model._deserialize(response)
        return model

    def DescribeInterconnectBorderGatewayRegions(self, request):
        """
        查询当前账号下边界网关可支持互联的节点与数据中心信息。边界网关可绑定CloudRouter以实现VPC的L3互联，本接口返回支持此功能的节点列表，可按节点ID或数据中心进行过滤。
        """
        response = self._api_call("DescribeInterconnectBorderGatewayRegions", request)
        model = models.DescribeInterconnectBorderGatewayRegionsResponse()
        model._deserialize(response)
        return model

    def ModifyBorderGatewayInterconnectCidr(self, request):
        """
        修改边界网关的互联IP网段。
        """
        response = self._api_call("ModifyBorderGatewayInterconnectCidr", request)
        model = models.ModifyBorderGatewayInterconnectCidrResponse()
        model._deserialize(response)
        return model

    def DescribeUnmanagedEgressIps(self, request):
        """
        查询满足条件的非托管出口IP列表，返回IP基础信息及带宽限速模式。
        """
        response = self._api_call("DescribeUnmanagedEgressIps", request)
        model = models.DescribeUnmanagedEgressIpsResponse()
        model._deserialize(response)
        return model

    def ModifyUnmanagedEgressIpBandwidthLimitMode(self, request):
        """
        修改指定非托管出口IP的带宽限速模式。
        """
        response = self._api_call("ModifyUnmanagedEgressIpBandwidthLimitMode", request)
        model = models.ModifyUnmanagedEgressIpBandwidthLimitModeResponse()
        model._deserialize(response)
        return model

    def InquiryPriceModifyUnmanagedEgressIpBandwidth(self, request):
        """
        查询调整非托管出口IP带宽后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceModifyUnmanagedEgressIpBandwidth", request)
        model = models.InquiryPriceModifyUnmanagedEgressIpBandwidthResponse()
        model._deserialize(response)
        return model

    def InquiryPriceChangeUnmanagedEgressIpInternetChargeType(self, request):
        """
        查询变更非托管出口IP网络计费模式后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceChangeUnmanagedEgressIpInternetChargeType", request)
        model = models.InquiryPriceChangeUnmanagedEgressIpInternetChargeTypeResponse()
        model._deserialize(response)
        return model

    def DescribeQosPolicyGroups(self, request):
        """
        查询一个或多个QoS策略组的详细信息。
        """
        response = self._api_call("DescribeQosPolicyGroups", request)
        model = models.DescribeQosPolicyGroupsResponse()
        model._deserialize(response)
        return model

    def CreateQosPolicyGroup(self, request):
        """
        创建一个QoS策略组，将EIP、IPv6或UNMANAGED出口IP纳入同一策略组实施共享带宽限速。
        """
        response = self._api_call("CreateQosPolicyGroup", request)
        model = models.CreateQosPolicyGroupResponse()
        model._deserialize(response)
        return model

    def ModifyQosPolicyGroup(self, request):
        """
        修改QoS策略组的名称或带宽限制。
        """
        response = self._api_call("ModifyQosPolicyGroup", request)
        model = models.ModifyQosPolicyGroupResponse()
        model._deserialize(response)
        return model

    def AddQosPolicyGroupMembers(self, request):
        """
        向QoS策略组中添加EIP、IPv6或UNMANAGED出口IP。
        """
        response = self._api_call("AddQosPolicyGroupMembers", request)
        model = models.AddQosPolicyGroupMembersResponse()
        model._deserialize(response)
        return model

    def RemoveQosPolicyGroupMembers(self, request):
        """
        从QoS策略组中移除成员。
        """
        response = self._api_call("RemoveQosPolicyGroupMembers", request)
        model = models.RemoveQosPolicyGroupMembersResponse()
        model._deserialize(response)
        return model

    def DeleteQosPolicyGroup(self, request):
        """
        删除一个QoS策略组。删除前需确保策略组内无成员。
        """
        response = self._api_call("DeleteQosPolicyGroup", request)
        model = models.DeleteQosPolicyGroupResponse()
        model._deserialize(response)
        return model

    def DescribeQosPolicyGroupTraffic(self, request):
        """
        查询QoS策略组的聚合流量监控数据。
        """
        response = self._api_call("DescribeQosPolicyGroupTraffic", request)
        model = models.DescribeQosPolicyGroupTrafficResponse()
        model._deserialize(response)
        return model

    def DescribeVpcs(self, request):
        """
        查询私有网络（VPC）列表，用户可以根据VPC ID、VPC名称等信息筛选。
        """
        response = self._api_call("DescribeVpcs", request)
        model = models.DescribeVpcsResponse()
        model._deserialize(response)
        return model

    def CreateVpc(self, request):
        """
        创建全球VPC。
        """
        response = self._api_call("CreateVpc", request)
        model = models.CreateVpcResponse()
        model._deserialize(response)
        return model

    def ModifyVpcAttribute(self, request):
        """
        修改私有网络（VPC）的相关属性。
        """
        response = self._api_call("ModifyVpcAttribute", request)
        model = models.ModifyVpcAttributeResponse()
        model._deserialize(response)
        return model

    def ModifyVpcsAttribute(self, request):
        """
        修改一个或多个VPC的属性。该接口只支持修改VPC的名称。
        """
        response = self._api_call("ModifyVpcsAttribute", request)
        model = models.ModifyVpcsAttributeResponse()
        model._deserialize(response)
        return model

    def DeleteVpc(self, request):
        """
        删除指定的VPC。
        """
        response = self._api_call("DeleteVpc", request)
        model = models.DeleteVpcResponse()
        model._deserialize(response)
        return model

    def DescribeSubnetRegions(self, request):
        """
        查询支持创建子网的节点，以及各节点是否支持IPv6。
        """
        response = self._api_call("DescribeSubnetRegions", request)
        model = models.DescribeSubnetRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeSubnets(self, request):
        """
        查询子网列表信息。可以根据子网ID、名称等信息筛选子网。
        """
        response = self._api_call("DescribeSubnets", request)
        model = models.DescribeSubnetsResponse()
        model._deserialize(response)
        return model

    def CreateSubnet(self, request):
        """
        创建子网。
        """
        response = self._api_call("CreateSubnet", request)
        model = models.CreateSubnetResponse()
        model._deserialize(response)
        return model

    def ModifySubnetAttribute(self, request):
        """
        修改子网属性。包括名称，CIDR等。
        """
        response = self._api_call("ModifySubnetAttribute", request)
        model = models.ModifySubnetAttributeResponse()
        model._deserialize(response)
        return model

    def ModifySubnetsAttribute(self, request):
        """
        批量修改子网的属性。
        """
        response = self._api_call("ModifySubnetsAttribute", request)
        model = models.ModifySubnetsAttributeResponse()
        model._deserialize(response)
        return model

    def ModifySubnetStackType(self, request):
        """
        修改指定子网的IP地址堆栈类型（IPv4 / IPv4_IPv6 / IPv6）。变更为双栈或纯IPv6时须配置IPv6类型及对应的CIDR地址块。
        """
        response = self._api_call("ModifySubnetStackType", request)
        model = models.ModifySubnetStackTypeResponse()
        model._deserialize(response)
        return model

    def DeleteSubnet(self, request):
        """
        删除一个子网。
        """
        response = self._api_call("DeleteSubnet", request)
        model = models.DeleteSubnetResponse()
        model._deserialize(response)
        return model

    def CreateSubnets(self, request):
        """
        在同一个VPC下批量创建多个子网。
        """
        response = self._api_call("CreateSubnets", request)
        model = models.CreateSubnetsResponse()
        model._deserialize(response)
        return model

    def DeleteSubnets(self, request):
        """
        删除一个或多个子网。
        """
        response = self._api_call("DeleteSubnets", request)
        model = models.DeleteSubnetsResponse()
        model._deserialize(response)
        return model

    def AssociateVpcCidrBlock(self, request):
        """
        为指定VPC添加一个附属IPv4网段。
        """
        response = self._api_call("AssociateVpcCidrBlock", request)
        model = models.AssociateVpcCidrBlockResponse()
        model._deserialize(response)
        return model

    def UnassociateVpcCidrBlock(self, request):
        """
        移除指定VPC的一个附属IPv4网段。
        """
        response = self._api_call("UnassociateVpcCidrBlock", request)
        model = models.UnassociateVpcCidrBlockResponse()
        model._deserialize(response)
        return model

    def AssociateSubnetIpv6CidrBlocks(self, request):
        """
        为公网IPv6子网添加一个或多个IPv6网段。
        """
        response = self._api_call("AssociateSubnetIpv6CidrBlocks", request)
        model = models.AssociateSubnetIpv6CidrBlocksResponse()
        model._deserialize(response)
        return model

    def UnassociateSubnetIpv6CidrBlock(self, request):
        """
        释放子网的一个IPv6网段。
        """
        response = self._api_call("UnassociateSubnetIpv6CidrBlock", request)
        model = models.UnassociateSubnetIpv6CidrBlockResponse()
        model._deserialize(response)
        return model

    def DescribeNatGatewayRegions(self, request):
        """
        查询支持售卖NAT网关的区域信息。
        """
        response = self._api_call("DescribeNatGatewayRegions", request)
        model = models.DescribeNatGatewayRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeAvailableBorderGateway(self, request):
        """
        查询可绑定NAT网关的边界网关列表。
        """
        response = self._api_call("DescribeAvailableBorderGateway", request)
        model = models.DescribeAvailableBorderGatewayResponse()
        model._deserialize(response)
        return model

    def InquiryPriceCreateNatGateway(self, request):
        """
        查询创建NAT网关的价格。
        """
        response = self._api_call("InquiryPriceCreateNatGateway", request)
        model = models.InquiryPriceCreateNatGatewayResponse()
        model._deserialize(response)
        return model

    def CreateNatGateway(self, request):
        """
        创建NAT网关。
        """
        response = self._api_call("CreateNatGateway", request)
        model = models.CreateNatGatewayResponse()
        model._deserialize(response)
        return model

    def DescribeNatGateways(self, request):
        """
        查询一个或多个NAT网关的详细信息。
        """
        response = self._api_call("DescribeNatGateways", request)
        model = models.DescribeNatGatewaysResponse()
        model._deserialize(response)
        return model

    def DescribeNatGatewayDetail(self, request):
        """
        查询指定NAT网关的详情，包含其DNAT与SNAT规则。
        """
        response = self._api_call("DescribeNatGatewayDetail", request)
        model = models.DescribeNatGatewayDetailResponse()
        model._deserialize(response)
        return model

    def ModifyNatGatewayAttribute(self, request):
        """
        修改指定NAT网关的名称、关联子网、ICMP回应及安全组配置。
        """
        response = self._api_call("ModifyNatGatewayAttribute", request)
        model = models.ModifyNatGatewayAttributeResponse()
        model._deserialize(response)
        return model

    def RenewNatGateway(self, request):
        """
        续费一个指定的NAT网关。
        """
        response = self._api_call("RenewNatGateway", request)
        model = models.RenewNatGatewayResponse()
        model._deserialize(response)
        return model

    def DeleteNatGateway(self, request):
        """
        删除一个指定的NAT网关。
        """
        response = self._api_call("DeleteNatGateway", request)
        model = models.DeleteNatGatewayResponse()
        model._deserialize(response)
        return model

    def CreateSnatEntry(self, request):
        """
        创建SNAT规则。
        """
        response = self._api_call("CreateSnatEntry", request)
        model = models.CreateSnatEntryResponse()
        model._deserialize(response)
        return model

    def ModifySnatEntry(self, request):
        """
        修改SNAT规则。
        """
        response = self._api_call("ModifySnatEntry", request)
        model = models.ModifySnatEntryResponse()
        model._deserialize(response)
        return model

    def DeleteSnatEntry(self, request):
        """
        删除SNAT规则。
        """
        response = self._api_call("DeleteSnatEntry", request)
        model = models.DeleteSnatEntryResponse()
        model._deserialize(response)
        return model

    def CreateDnatEntry(self, request):
        """
        创建DNAT规则。
        """
        response = self._api_call("CreateDnatEntry", request)
        model = models.CreateDnatEntryResponse()
        model._deserialize(response)
        return model

    def ModifyDnatEntry(self, request):
        """
        修改DNAT规则。
        """
        response = self._api_call("ModifyDnatEntry", request)
        model = models.ModifyDnatEntryResponse()
        model._deserialize(response)
        return model

    def DeleteDnatEntry(self, request):
        """
        删除DNAT规则。
        """
        response = self._api_call("DeleteDnatEntry", request)
        model = models.DeleteDnatEntryResponse()
        model._deserialize(response)
        return model

    def DescribeNatGatewayNewConnsMonitorData(self, request):
        """
        查询一段时间的NAT网关每秒新建连接数（CPS，All/In/Out）监控数据。
        """
        response = self._api_call("DescribeNatGatewayNewConnsMonitorData", request)
        model = models.DescribeNatGatewayNewConnsMonitorDataResponse()
        model._deserialize(response)
        return model

    def CreatePolicy(self, request):
        """
        创建一个DDoS防护策略。
        """
        response = self._api_call("CreatePolicy", request)
        model = models.CreatePolicyResponse()
        model._deserialize(response)
        return model

    def DescribePolicys(self, request):
        """
        查询账户下的DDoS防护策略信息，支持按策略ID、策略名称筛选，支持标签过滤和分页查询。
        """
        response = self._api_call("DescribePolicys", request)
        model = models.DescribePolicysResponse()
        model._deserialize(response)
        return model

    def DescribePolicyDetail(self, request):
        """
        查询指定DDoS防护策略的详细配置，包括黑白名单、封禁协议、区域封禁、特征过滤及流量控制规则等。
        """
        response = self._api_call("DescribePolicyDetail", request)
        model = models.DescribePolicyDetailResponse()
        model._deserialize(response)
        return model

    def ModifyPolicy(self, request):
        """
        修改指定DDoS防护策略的配置，包括策略名称、IP黑白名单、封禁协议、区域封禁、特征过滤及流量控制规则。
        """
        response = self._api_call("ModifyPolicy", request)
        model = models.ModifyPolicyResponse()
        model._deserialize(response)
        return model

    def AttachToPolicy(self, request):
        """
        将一个或多个IP添加到指定DDoS防护策略的防护对象中。
        """
        response = self._api_call("AttachToPolicy", request)
        model = models.AttachToPolicyResponse()
        model._deserialize(response)
        return model

    def DetachFromPolicy(self, request):
        """
        将一个或多个IP从指定DDoS防护策略的防护对象中移除。
        """
        response = self._api_call("DetachFromPolicy", request)
        model = models.DetachFromPolicyResponse()
        model._deserialize(response)
        return model

    def DescribePolicyRegions(self, request):
        """
        查询DDoS防护策略中区域封禁功能支持的可选地区列表，用于配置防护策略`blockRegions`参数前的参考。
        """
        response = self._api_call("DescribePolicyRegions", request)
        model = models.DescribePolicyRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeReflectUdpPortOptions(self, request):
        """
        查询DDoS防护策略中UDP反射攻击防护功能的默认封禁源端口列表，用于配置防护策略`reflectUdpPort`参数前的参考。
        """
        response = self._api_call("DescribeReflectUdpPortOptions", request)
        model = models.DescribeReflectUdpPortOptionsResponse()
        model._deserialize(response)
        return model

    def DeletePolicy(self, request):
        """
        删除指定的DDoS防护策略。
        """
        response = self._api_call("DeletePolicy", request)
        model = models.DeletePolicyResponse()
        model._deserialize(response)
        return model

    def DescribeDDosEventDetail(self, request):
        """
        查询指定DDoS攻击事件的详细信息。
        """
        response = self._api_call("DescribeDDosEventDetail", request)
        model = models.DescribeDDosEventDetailResponse()
        model._deserialize(response)
        return model

    def DescribeDDosAllEventList(self, request):
        """
        查询DDoS攻击事件列表。
        """
        response = self._api_call("DescribeDDosAllEventList", request)
        model = models.DescribeDDosAllEventListResponse()
        model._deserialize(response)
        return model

    def DescribeSecurityGroups(self, request):
        """
        查询账户下的安全组信息，支持按安全组ID、名称或是否为默认安全组进行筛选，支持分页查询。
        """
        response = self._api_call("DescribeSecurityGroups", request)
        model = models.DescribeSecurityGroupsResponse()
        model._deserialize(response)
        return model

    def CreateSecurityGroup(self, request):
        """
        创建一个安全组。
        """
        response = self._api_call("CreateSecurityGroup", request)
        model = models.CreateSecurityGroupResponse()
        model._deserialize(response)
        return model

    def ModifySecurityGroupsAttribute(self, request):
        """
        修改安全组的属性（目前只支持修改安全组的名称）。
        """
        response = self._api_call("ModifySecurityGroupsAttribute", request)
        model = models.ModifySecurityGroupsAttributeResponse()
        model._deserialize(response)
        return model

    def DeleteSecurityGroup(self, request):
        """
        删除一个安全组。
        """
        response = self._api_call("DeleteSecurityGroup", request)
        model = models.DeleteSecurityGroupResponse()
        model._deserialize(response)
        return model

    def DescribeSecurityGroupRule(self, request):
        """
        查询指定安全组内的规则。
        """
        response = self._api_call("DescribeSecurityGroupRule", request)
        model = models.DescribeSecurityGroupRuleResponse()
        model._deserialize(response)
        return model

    def ConfigureSecurityGroupRules(self, request):
        """
        配置安全组规则。
        """
        response = self._api_call("ConfigureSecurityGroupRules", request)
        model = models.ConfigureSecurityGroupRulesResponse()
        model._deserialize(response)
        return model

    def AssignSecurityGroupVpc(self, request):
        """
        为指定VPC更换绑定的安全组。
        """
        response = self._api_call("AssignSecurityGroupVpc", request)
        model = models.AssignSecurityGroupVpcResponse()
        model._deserialize(response)
        return model

    def UnAssignSecurityGroupVpc(self, request):
        """
        解除指定VPC与安全组的绑定关系。
        """
        response = self._api_call("UnAssignSecurityGroupVpc", request)
        model = models.UnAssignSecurityGroupVpcResponse()
        model._deserialize(response)
        return model

    def CreatePlacementGroup(self, request):
        """
        创建一个置放组。
        """
        response = self._api_call("CreatePlacementGroup", request)
        model = models.CreatePlacementGroupResponse()
        model._deserialize(response)
        return model

    def ModifyPlacementGroupAttributes(self, request):
        """
        修改置放组的名称、分区数、亲和度等属性。
        """
        response = self._api_call("ModifyPlacementGroupAttributes", request)
        model = models.ModifyPlacementGroupAttributesResponse()
        model._deserialize(response)
        return model

    def DescribePlacementGroups(self, request):
        """
        查询一个或多个置放组的信息。用户可以根据置放组ID、名称或可用区等条件来查询置放组的详细信息。
        """
        response = self._api_call("DescribePlacementGroups", request)
        model = models.DescribePlacementGroupsResponse()
        model._deserialize(response)
        return model

    def DeletePlacementGroups(self, request):
        """
        删除一个或多个置放组。删除后置放组内所有实例解除放置策略约束。
        """
        response = self._api_call("DeletePlacementGroups", request)
        model = models.DeletePlacementGroupsResponse()
        model._deserialize(response)
        return model

    def ModifyInstancePlacement(self, request):
        """
        将实例加入置放组、从一个置放组迁移到另一个、或从置放组移除。
        """
        response = self._api_call("ModifyInstancePlacement", request)
        model = models.ModifyInstancePlacementResponse()
        model._deserialize(response)
        return model

    def CreateHaVip(self, request):
        """
        创建一个高可用虚拟IP。
        """
        response = self._api_call("CreateHaVip", request)
        model = models.CreateHaVipResponse()
        model._deserialize(response)
        return model

    def DescribeHaVips(self, request):
        """
        查询一个或多个高可用虚拟IP的详细信息。
        """
        response = self._api_call("DescribeHaVips", request)
        model = models.DescribeHaVipsResponse()
        model._deserialize(response)
        return model

    def ModifyHaVipAttribute(self, request):
        """
        修改高可用虚拟IP的名称或绑定的安全组。
        """
        response = self._api_call("ModifyHaVipAttribute", request)
        model = models.ModifyHaVipAttributeResponse()
        model._deserialize(response)
        return model

    def DeleteHaVip(self, request):
        """
        删除高可用虚拟IP。
        """
        response = self._api_call("DeleteHaVip", request)
        model = models.DeleteHaVipResponse()
        model._deserialize(response)
        return model

    def AssociateHaVip(self, request):
        """
        将高可用虚拟IP绑定到一台ZEC实例。
        """
        response = self._api_call("AssociateHaVip", request)
        model = models.AssociateHaVipResponse()
        model._deserialize(response)
        return model

    def UnassociateHaVip(self, request):
        """
        将高可用虚拟IP从实例解绑。
        """
        response = self._api_call("UnassociateHaVip", request)
        model = models.UnassociateHaVipResponse()
        model._deserialize(response)
        return model

    def AssignNetworkInterfaceIpv6(self, request):
        """
        为指定网卡分配IPv6地址。
        """
        response = self._api_call("AssignNetworkInterfaceIpv6", request)
        model = models.AssignNetworkInterfaceIpv6Response()
        model._deserialize(response)
        return model

    def UnassignNetworkInterfaceIpv6(self, request):
        """
        释放指定网卡上的IPv6地址。
        """
        response = self._api_call("UnassignNetworkInterfaceIpv6", request)
        model = models.UnassignNetworkInterfaceIpv6Response()
        model._deserialize(response)
        return model

    def ModifyIpv6Bandwidth(self, request):
        """
        调整公网IPv6的带宽限速。
        """
        response = self._api_call("ModifyIpv6Bandwidth", request)
        model = models.ModifyIpv6BandwidthResponse()
        model._deserialize(response)
        return model

    def ModifyIpv6TrafficPackage(self, request):
        """
        调整公网IPv6流量包。
        """
        response = self._api_call("ModifyIpv6TrafficPackage", request)
        model = models.ModifyIpv6TrafficPackageResponse()
        model._deserialize(response)
        return model

    def DeleteIpv6Addresses(self, request):
        """
        批量删除公网IPv6。逐个独立处理，部分失败不影响其余项，失败项通过failedIpv6Addresses返回其错误码与错误信息。
        """
        response = self._api_call("DeleteIpv6Addresses", request)
        model = models.DeleteIpv6AddressesResponse()
        model._deserialize(response)
        return model

    def InquiryPricePublicIpv6(self, request):
        """
        查询分配公网IPv6的价格，支持流量包与固定带宽两种计费方式。
        """
        response = self._api_call("InquiryPricePublicIpv6", request)
        model = models.InquiryPricePublicIpv6Response()
        model._deserialize(response)
        return model

    def InquiryPriceModifyIpv6Bandwidth(self, request):
        """
        查询调整IPv6带宽后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceModifyIpv6Bandwidth", request)
        model = models.InquiryPriceModifyIpv6BandwidthResponse()
        model._deserialize(response)
        return model

    def InquiryPriceChangeIpv6InternetChargeType(self, request):
        """
        查询变更IPv6网络计费模式后的价格。同时通过previousPrices返回变更前各计费项当前生效的价格，用于对比出哪些计费项发生了调价。
        """
        response = self._api_call("InquiryPriceChangeIpv6InternetChargeType", request)
        model = models.InquiryPriceChangeIpv6InternetChargeTypeResponse()
        model._deserialize(response)
        return model

    def ModifyNetworkInterfacePublicIPv6BandwidthLimitMode(self, request):
        """
        修改指定公网IPv6的带宽限速模式。
        """
        response = self._api_call("ModifyNetworkInterfacePublicIPv6BandwidthLimitMode", request)
        model = models.ModifyNetworkInterfacePublicIPv6BandwidthLimitModeResponse()
        model._deserialize(response)
        return model

    def DescribeIpv6Addresses(self, request):
        """
        指定条件查询已分配的公网IPv6信息。用户可以根据ID、名称、绑定的资源等信息来搜索。
        """
        response = self._api_call("DescribeIpv6Addresses", request)
        model = models.DescribeIpv6AddressesResponse()
        model._deserialize(response)
        return model

    def DescribeNetworkInterfacePublicIPv6(self, request):
        """
        查询指定弹性网卡（vNIC）上已分配的公网IPv6地址及其计费、带宽配置信息。
        """
        response = self._api_call("DescribeNetworkInterfacePublicIPv6", request)
        model = models.DescribeNetworkInterfacePublicIPv6Response()
        model._deserialize(response)
        return model

    def DescribeUsableByoAsns(self, request):
        """
        返回可作为BYOIP起源ASN使用的ASN号列表。
        """
        response = self._api_call("DescribeUsableByoAsns", request)
        model = models.DescribeUsableByoAsnsResponse()
        model._deserialize(response)
        return model

    def VerifyByoAsn(self, request):
        """
        确认指定自带ASN在RIR上的export声明是否已生效。
        """
        response = self._api_call("VerifyByoAsn", request)
        model = models.VerifyByoAsnResponse()
        model._deserialize(response)
        return model

    def RegenerateByoAsnVerifyCode(self, request):
        """
        为指定自带ASN重新签发校验码，旧校验码同时失效。
        """
        response = self._api_call("RegenerateByoAsnVerifyCode", request)
        model = models.RegenerateByoAsnVerifyCodeResponse()
        model._deserialize(response)
        return model

    def CreateByoAsn(self, request):
        """
        提交自带ASN并获取用于归属校验的校验码。
        """
        response = self._api_call("CreateByoAsn", request)
        model = models.CreateByoAsnResponse()
        model._deserialize(response)
        return model

    def DeleteByoAsn(self, request):
        """
        删除指定自带ASN。删除前需确保该ASN下没有已宣告的BYOIP段。
        """
        response = self._api_call("DeleteByoAsn", request)
        model = models.DeleteByoAsnResponse()
        model._deserialize(response)
        return model

    def DescribeByoAsns(self, request):
        """
        查询一个或多个自带ASN的详细信息。
        """
        response = self._api_call("DescribeByoAsns", request)
        model = models.DescribeByoAsnsResponse()
        model._deserialize(response)
        return model

