#  Zenlayer.com Inc.
#  Copyright (c) 2014-2024 All Rights Reserved.
from zenlayercloud.zks.v20261201 import models
from zenlayercloud.common.abstract_client import AbstractClient


class ZksClient(AbstractClient):
    _api_version = "2026-12-01"
    _service = "zks"

    def DescribeKubernetesServiceStatus(self, request):
        """
        查询当前团队是否已授权Kubernetes服务。
        """
        response = self._api_call("DescribeKubernetesServiceStatus", request)
        model = models.DescribeKubernetesServiceStatusResponse()
        model._deserialize(response)
        return model

    def EnableKubernetesService(self, request):
        """
        为当前账号开通托管Kubernetes服务，授权平台以您的账号在云上创建集群所需的网络、负载均衡等资源。
        """
        response = self._api_call("EnableKubernetesService", request)
        model = models.EnableKubernetesServiceResponse()
        model._deserialize(response)
        return model

    def DescribeClusterRegions(self, request):
        """
        查询支持创建集群的节点。
        """
        response = self._api_call("DescribeClusterRegions", request)
        model = models.DescribeClusterRegionsResponse()
        model._deserialize(response)
        return model

    def DescribeClusterSpecs(self, request):
        """
        查询可用于创建集群的规格及其能力与管理费。
        """
        response = self._api_call("DescribeClusterSpecs", request)
        model = models.DescribeClusterSpecsResponse()
        model._deserialize(response)
        return model

    def DescribeKubernetesVersions(self, request):
        """
        查询节点支持的Kubernetes版本。
        """
        response = self._api_call("DescribeKubernetesVersions", request)
        model = models.DescribeKubernetesVersionsResponse()
        model._deserialize(response)
        return model

    def InquiryPriceCreateCluster(self, request):
        """
        查询创建集群的价格，包括集群管理费，以及创建在您账号下的负载均衡、NAT网关、弹性公网IP等依赖资源的价格。
        """
        response = self._api_call("InquiryPriceCreateCluster", request)
        model = models.InquiryPriceCreateClusterResponse()
        model._deserialize(response)
        return model

    def CreateCluster(self, request):
        """
        创建托管Kubernetes集群。
        """
        response = self._api_call("CreateCluster", request)
        model = models.CreateClusterResponse()
        model._deserialize(response)
        return model

    def DescribeClusters(self, request):
        """
        查询集群列表。
        """
        response = self._api_call("DescribeClusters", request)
        model = models.DescribeClustersResponse()
        model._deserialize(response)
        return model

    def DescribeClusterDetail(self, request):
        """
        查询单个集群的详细信息。
        """
        response = self._api_call("DescribeClusterDetail", request)
        model = models.DescribeClusterDetailResponse()
        model._deserialize(response)
        return model

    def DescribeClusterResources(self, request):
        """
        查询系统为集群创建的VPC、子网、安全组、负载均衡等关联资源。
        """
        response = self._api_call("DescribeClusterResources", request)
        model = models.DescribeClusterResourcesResponse()
        model._deserialize(response)
        return model

    def InquiryPriceModifyClusterEndpoint(self, request):
        """
        查询开启集群API Server公网访问时新建公网IP的价格。
        """
        response = self._api_call("InquiryPriceModifyClusterEndpoint", request)
        model = models.InquiryPriceModifyClusterEndpointResponse()
        model._deserialize(response)
        return model

    def ModifyClusterEndpoint(self, request):
        """
        开启或关闭集群API Server的公网访问（异步）。
        """
        response = self._api_call("ModifyClusterEndpoint", request)
        model = models.ModifyClusterEndpointResponse()
        model._deserialize(response)
        return model

    def ModifyClusterAttribute(self, request):
        """
        修改集群的名称与维护窗口。
        """
        response = self._api_call("ModifyClusterAttribute", request)
        model = models.ModifyClusterAttributeResponse()
        model._deserialize(response)
        return model

    def DeleteCluster(self, request):
        """
        删除集群（异步），释放平台为集群创建的资源。
        """
        response = self._api_call("DeleteCluster", request)
        model = models.DeleteClusterResponse()
        model._deserialize(response)
        return model

    def DescribeWorkerImages(self, request):
        """
        查询可用于创建节点池的节点镜像，与集群当前 Kubernetes 版本匹配。
        """
        response = self._api_call("DescribeWorkerImages", request)
        model = models.DescribeWorkerImagesResponse()
        model._deserialize(response)
        return model

    def CreateNodePool(self, request):
        """
        创建节点池，并按初始节点数在您账号下创建 Worker 实例并加入集群。
        """
        response = self._api_call("CreateNodePool", request)
        model = models.CreateNodePoolResponse()
        model._deserialize(response)
        return model

    def ScaleNodePool(self, request):
        """
        为节点池新增节点。
        """
        response = self._api_call("ScaleNodePool", request)
        model = models.ScaleNodePoolResponse()
        model._deserialize(response)
        return model

    def DescribeNodePools(self, request):
        """
        查询集群的节点池列表。
        """
        response = self._api_call("DescribeNodePools", request)
        model = models.DescribeNodePoolsResponse()
        model._deserialize(response)
        return model

    def DescribeClusterNodes(self, request):
        """
        查询集群的 Worker 节点列表。
        """
        response = self._api_call("DescribeClusterNodes", request)
        model = models.DescribeClusterNodesResponse()
        model._deserialize(response)
        return model

    def ModifyNodePoolAttribute(self, request):
        """
        修改节点池的名称、安全组、子网、节点公网IP、容器运行时与版本，以及节点标签、污点、kubelet 与 containerd 配置。
        """
        response = self._api_call("ModifyNodePoolAttribute", request)
        model = models.ModifyNodePoolAttributeResponse()
        model._deserialize(response)
        return model

    def RemoveNodePoolNodes(self, request):
        """
        排空并移出指定节点（可跨节点池），并释放对应的实例。
        """
        response = self._api_call("RemoveNodePoolNodes", request)
        model = models.RemoveNodePoolNodesResponse()
        model._deserialize(response)
        return model

    def DeleteNodePool(self, request):
        """
        删除节点池，并移出、释放池内全部节点。
        """
        response = self._api_call("DeleteNodePool", request)
        model = models.DeleteNodePoolResponse()
        model._deserialize(response)
        return model

    def DescribeNodePoolInstanceTypes(self, request):
        """
        查询单节点可分配的 Pod 地址数满足要求、可用于创建节点池的实例规格，及每个规格的最大 Pod 数上限。
        """
        response = self._api_call("DescribeNodePoolInstanceTypes", request)
        model = models.DescribeNodePoolInstanceTypesResponse()
        model._deserialize(response)
        return model

    def DescribeClusterUserKubeconfig(self, request):
        """
        为当前用户获取访问集群的 kubeconfig。
        """
        response = self._api_call("DescribeClusterUserKubeconfig", request)
        model = models.DescribeClusterUserKubeconfigResponse()
        model._deserialize(response)
        return model

    def DescribeClusterCredentials(self, request):
        """
        查询集群上已签发的访问凭据。
        """
        response = self._api_call("DescribeClusterCredentials", request)
        model = models.DescribeClusterCredentialsResponse()
        model._deserialize(response)
        return model

    def RevokeClusterCredential(self, request):
        """
        撤销一张未过期的访问凭据。
        """
        response = self._api_call("RevokeClusterCredential", request)
        model = models.RevokeClusterCredentialResponse()
        model._deserialize(response)
        return model

    def DeleteClusterCredential(self, request):
        """
        删除一张已过期或已撤销的访问凭据记录。
        """
        response = self._api_call("DeleteClusterCredential", request)
        model = models.DeleteClusterCredentialResponse()
        model._deserialize(response)
        return model

    def DescribeAddons(self, request):
        """
        查询指定集群或指定节点与Kubernetes版本可用的组件，以及组件的版本、配置Schema与支持的操作。
        """
        response = self._api_call("DescribeAddons", request)
        model = models.DescribeAddonsResponse()
        model._deserialize(response)
        return model

    def DescribeAddon(self, request):
        """
        查询组件指定版本或最新版本的信息，以及可升级到的更新版本。
        """
        response = self._api_call("DescribeAddon", request)
        model = models.DescribeAddonResponse()
        model._deserialize(response)
        return model

    def DescribeClusterAddons(self, request):
        """
        查询集群中已安装的组件及其状态。
        """
        response = self._api_call("DescribeClusterAddons", request)
        model = models.DescribeClusterAddonsResponse()
        model._deserialize(response)
        return model

    def InstallClusterAddons(self, request):
        """
        在集群中安装一个或多个组件（异步）。
        """
        response = self._api_call("InstallClusterAddons", request)
        model = models.InstallClusterAddonsResponse()
        model._deserialize(response)
        return model

    def ModifyClusterAddon(self, request):
        """
        修改集群中已安装组件的配置（异步）。
        """
        response = self._api_call("ModifyClusterAddon", request)
        model = models.ModifyClusterAddonResponse()
        model._deserialize(response)
        return model

    def UpgradeClusterAddons(self, request):
        """
        将集群中的一个或多个组件升级到指定版本（异步）。
        """
        response = self._api_call("UpgradeClusterAddons", request)
        model = models.UpgradeClusterAddonsResponse()
        model._deserialize(response)
        return model

    def UninstallClusterAddons(self, request):
        """
        卸载集群中的一个或多个组件（异步）。
        """
        response = self._api_call("UninstallClusterAddons", request)
        model = models.UninstallClusterAddonsResponse()
        model._deserialize(response)
        return model

    def DescribeClusterTasks(self, request):
        """
        查询集群的任务列表，不含阶段明细。
        """
        response = self._api_call("DescribeClusterTasks", request)
        model = models.DescribeClusterTasksResponse()
        model._deserialize(response)
        return model

    def DescribeClusterTaskDetail(self, request):
        """
        查询集群任务的详情，含全部阶段的进度。
        """
        response = self._api_call("DescribeClusterTaskDetail", request)
        model = models.DescribeClusterTaskDetailResponse()
        model._deserialize(response)
        return model

    def DescribeClusterRoles(self, request):
        """
        查询可授予用户的角色，包含预置角色和集群里已有的自定义角色。
        """
        response = self._api_call("DescribeClusterRoles", request)
        model = models.DescribeClusterRolesResponse()
        model._deserialize(response)
        return model

    def DescribeClusterNamespaces(self, request):
        """
        查询集群里的命名空间。
        """
        response = self._api_call("DescribeClusterNamespaces", request)
        model = models.DescribeClusterNamespacesResponse()
        model._deserialize(response)
        return model

    def DescribeClusterUserPermissions(self, request):
        """
        按用户或按集群查询授权。
        """
        response = self._api_call("DescribeClusterUserPermissions", request)
        model = models.DescribeClusterUserPermissionsResponse()
        model._deserialize(response)
        return model

    def DescribeClusterUsers(self, request):
        """
        按用户汇总查询在集群上有授权的用户。
        """
        response = self._api_call("DescribeClusterUsers", request)
        model = models.DescribeClusterUsersResponse()
        model._deserialize(response)
        return model

    def GrantClusterPermissions(self, request):
        """
        给一个或多个用户授予集群的权限（异步）。
        """
        response = self._api_call("GrantClusterPermissions", request)
        model = models.GrantClusterPermissionsResponse()
        model._deserialize(response)
        return model

    def RevokeClusterPermissions(self, request):
        """
        撤销用户在集群上的授权（异步）。
        """
        response = self._api_call("RevokeClusterPermissions", request)
        model = models.RevokeClusterPermissionsResponse()
        model._deserialize(response)
        return model

