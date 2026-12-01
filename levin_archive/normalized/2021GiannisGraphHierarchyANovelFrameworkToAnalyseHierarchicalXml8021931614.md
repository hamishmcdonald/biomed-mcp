---
title: "Graph hierarchy: a novel framework to analyse hierarchical structures in complex networks"
year: "2021"
doi: "10.1038/s41598-021-93161-4"
source_format: "xml"
source_path: "levin_archive/papers/2021GiannisGraphHierarchyANovelFrameworkToAnalyseHierarchical.xml"
quality: "ok"
quality_reasons: ""
---

# Graph hierarchy: a novel framework to analyse hierarchical structures in complex networks

## Abstract

Trophic coherence, a measure of a graph’s hierarchical organisation, has been shown to be linked to a graph’s structural and dynamical aspects such as cyclicity, stability and normality. Trophic levels of vertices can reveal their functional properties, partition and rank the vertices accordingly. Trophic levels and hence trophic coherence can only be defined on graphs with basal vertices, i.e. vertices with zero in-degree. Consequently, trophic analysis of graphs had been restricted until now. In this paper we introduce a hierarchical framework which can be defined on any simple graph. Within this general framework, we develop several metrics: hierarchical levels, a generalisation of the notion of trophic levels, influence centrality, a measure of a vertex’s ability to influence dynamics, and democracy coefficient, a measure of overall feedback in the system. We discuss how our generalisation relates to previous attempts and what new insights are illuminated on the topological and dynamical aspects of graphs. Finally, we show how the hierarchical structure of a network relates to the incidence rate in a SIS epidemic model and the economic insights we can gain through it.

Subject terms: Complex networks, Applied mathematics

## Introduction

Patient zero is the start of an epidemic that spreads through a city. A rumour spreads like wildfire amongst a group of friends. An accident happens on the road and the associated disturbance spreads congestion throughout the road network in the vicinity of the incident. These are just a small number of examples of real life processes involving the directed flow of some quantity, whether it be information or physical, across a graph structure. Graphs are omnipresent and they constitute many of the complex systems that underlie much of our infrastructure and social interactions as well as ecological and biological systems that control and regulate life. Since the turn of the millennium there has been an explosion of research in network science{{cite key="CR1" doi="10.1137/S003614450342480" label="1." text="1."}},{{cite key="CR2" doi="10.1038/30918" pmid="9623998" label="2." text="2."}}. Understanding how signals or processes percolate through a graph and what role topology and structure play, has been a key research aim{{cite key="CR3" label="3." text="3."}}.

Hierarchical structure is pervasive across complex networks with examples spanning from neuroscience{{cite key="CR4" doi="10.1038/nn.4502" pmid="28230844" label="4." text="4."}}, economics{{cite key="CR5" doi="10.1257/aer.102.3.412" label="5." text="5."}}, social organisations{{cite key="CR6" label="6." text="6."}}, urban systems{{cite key="CR7" label="7." text="7."}}, communications{{cite key="CR8" doi="10.1103/PhysRevE.65.066130" pmid="12188806" label="8." text="8."}}, pharmaceuticals{{cite key="CR9" doi="10.1016/j.pharmthera.2013.01.016" pmid="23384594" label="9." text="9."}} and biology{{cite key="CR10" doi="10.1186/s13059-015-0624-2" pmid="25880651" label="10." text="10."}}, particularly metabolic{{cite key="CR11" doi="10.1126/science.1073374" pmid="12202830" label="11." text="11."}} and gene networks{{cite key="CR12" doi="10.1038/nature11245" pmid="22955619" label="12." text="12."}}. Previous work, such as{{cite key="CR13" doi="10.1103/PhysRevE.67.026112" pmid="12636753" label="13." text="13."}}–{{cite key="CR17" doi="10.1103/PhysRevLett.92.178702" pmid="15169201" label="17." text="17."}} and{{cite key="CR18" doi="10.1371/journal.pone.0190825" pmid="29381761" label="18." text="18."}} attempt to further advance the study of hierarchical structures in complex graphs from various perspectives. These approaches typically cast hierarchy into a dichotomy; hierarchy in terms of a modular organisation known as nested hierarchy, an instance of community structure, or alternatively, a directed flow hierarchy. Our framework covers both the order and flow hierarchy approaches. Our work directly generalises the trophic approach and makes its topological connections explicit.

Graphs play a significant role in ecology where graph tools are used to understand the complex ecosystems and food webs that are present in our environment{{cite key="CR19" doi="10.3354/meps273291" label="19." text="19."}},{{cite key="CR20" doi="10.1111/j.1365-2656.2008.01460.x" pmid="19120606" label="20." text="20."}}. Ecological networks are directed graphs representing biological interactions and exhibit a natural trophic structure. Researchers have defined the notion of trophic levels to illustrate the hierarchical nature of these graphs{{cite key="CR21" doi="10.1016/0022-5193(80)90288-X" label="21." text="21."}}. The trophic incoherence parameter was introduced as a measure of how neatly a graph can be partitioned into discrete trophic levels. Research has shown that trophic incoherence is a proxy for the stability of a food web{{cite key="CR22" doi="10.1073/pnas.1409077111" pmid="25468963" label="22." text="22."}} and found that the lack of cycles in a graph is inherently linked with the trophic coherence of a graph{{cite key="CR23" doi="10.1073/pnas.1613786114" pmid="28512222" label="23." text="23."}}. These ideas have been used to analyse the spread of infections on a graph{{cite key="CR24" doi="10.1063/1.4953160" pmid="27368799" label="24." text="24."}}, and to assess robustness and resilience of rail networks{{cite key="CR25" doi="10.1098/rsos.181301" pmid="30891266" label="25." text="25."}}. This illustrates a link between the stability and dynamics of graph processes, and the underlying structure of the graph.

Trophic analysis can only be conducted for graphs with basal vertices, i.e. vertices with no in-edges. In this paper we propose a framework that generalises trophic analysis to any graph. We introduce two new centrality measures and two new graph coefficients:

*Hierarchical levels* is a generalisation of the notion of trophic levels and describes each vertex’s rank with respect to “energy or “information” flow.

*Influence centrality* is a measure of a vertex’s ability to influence the long term state of the graph.

The *democracy coefficient* measures the feedback that is present in the graph.

The *hierarchical incoherence parameter* is a straightforward generalisation of trophic incoherence.

Vertices with high influence centrality have different functions in different contexts. In ecology, these are the basal species at the bottom of the food web; in epidemiology, they form the outbreak zone; and in morning transportation, the commuter towns. This is intimately tied with the study of the controllability of complex systems{{cite key="CR26" doi="10.1038/nature10011" pmid="21562557" label="26." text="26."}}.The democracy coefficient is intimately related to the source subgraphs of the graph, which are subgraphs that are not influenced by the rest of the graph. We explore the effect that the democracy coefficient and the hierarchical incoherence parameter have on the spread of an infection by modelling a contagion dynamics.

## Preliminaries

In this article we follow the convention of flow networks and we will call a vertex with no in-neighbours a *source*. Such vertices in the context of food webs are called basal. Similarly, a vertex with no out-neighbours will be called a *sink*.

We will consider weighted simple directed graphs and we will use *G* to denote them. If a graph is undirected, it can be turned into a directed graph by replacing each undirected edge by a pair of directed edges. We will denote by GT the transpose graph of *G*, i.e. the graph we get if we reverse the direction of all edges in *G*. We will denote by So(G) and Si(G) the set of all source and sink vertices, respectively. Moreover, if *H* is a subgraph of *G*, we will denote by G\H the graph that we get by removing from *G* all vertices in *H* with all the edges that are adjacent to them. We will call the “graph” G\G the *empty graph*.

We will shift our point of view from energy flow to information flow and we consider the following dynamics on a weighted graph. We assign a colour to each vertex. Then, at each time step a vertex chooses at random a vertex between itself and its in-neighbours with a probability proportional to the weighted in-degree. Its own weight is always 1. Then all vertices update their colour to the colour of their chosen vertex simultaneously. We will call this *forward influence dynamics*. In this dynamics, source vertices are important because they stay in their original colour forever. We define *backward influence dynamics* to be the same process on the transpose graph, i.e. the colour of a vertex is updated by considering the out-neighbours instead of the in-neighbours. Similarly to the forward influence dynamics, a sink vertex will remain in its original colour for ever.

## Definition 2.1

A graph *G* is called *simply forward influenced* if So(G) and G\So(G) are not empty and for any v∈G\So(G) there exists u∈So(G) such that there is a directed path from *u* to *v*. Similarly, *G* will be called *simply backward influenced* if its transpose graph GT is *simply forward influenced*.

Food webs are typically simply forward influenced. We prove in the Supplemental Material (SM) that trophic levels can be defined on a graph if and only if it is simply forward influenced. Sources in a graph do not have to be single vertices, they can also be subgraphs. This leads us to the following definition.

## Definition 2.2

Let *G* be a weakly connected graph and Γ a subgraph of *G*. A subgraph Γ is called a source subgraph of *G* if there is no edge from G\Γ to Γ. A source subgraph Γ is a *minimal source subgraph* of *G* if the only subgraph of Γ that is a source subgraph of *G* is Γ itself. A subgraph Γ is a *minimal sink subgraph* if it is a minimal source subgraph for the transpose graph, GT.

For example in Fig. 1a the subgraph that consists of the blue and the red vertices is a source subgraph, however it is not minimal. The blue subgraph is a minimal source subgraph, since if we make it any smaller it stops being a source subgraph. We show later that a minimal source subgraph is strongly connected.

## Definition 2.3

For a weakly connected graph *G*, let Γ1, ⋯, Γl be its minimal source subgraphs and let Δ1, ⋯, Δl be its minimal sink subgraphs. The subgraph Ff (resp. Fb) that we get if we remove all edges that belong to Γi’s (resp. Δi’s) from *G* and delete all isolated vertices is called the *simply forward* (resp. *backward*) *influenced subgraph* of *G*. We call the set {Γ1, ⋯, Γl, Ff} (resp. {Δ1, ⋯, Δl, Fb}) the *forward* (resp. *backward*) *hierarchical decomposition* of *G*. The subgraph *C* that we get if we remove all edges that belong to Γi’s and Δi’s from *G* and delete all isolated vertices is called *core subgraph* of *G* and the set {Γ1, ⋯, Γl, *C*, Δ1, ⋯, Δl} is called the *hierarchical decomposition* of *G*.

If the hierarchical decomposition of *G* is non-trivial, i.e. Γ1=Δ1=G, we call *G* hierarchically decomposable.

If a graph *G* is strongly connected, its hierarchical decomposition is trivial. We prove in SM that a graph is not hierarchically decomposable if and only if it is strongly connected. Notice that if *G* is hierarchically decomposable, then GT is also hierarchically decomposable. An example of a hierarchically decomposable graph, its maximal simply influenced subgraphs and its core subgraph can be seen in Fig. 1.

The hierarchical decomposition of a graph can be compared to the bow-tie structure of graphs{{cite key="CR27" doi="10.1038/s41598-019-49537-8" pmid="31511576" label="27." text="27."}}. The input comprises of the source subgraphs and the output comprises of the sink subgraph. Finally, the core is comprised of the vertices that cannot reach the input and cannot be reached by the output. The difference is that in our case we do not impose the restriction that the core has to be strongly connected.

## Definition 2.4

Let *G* be a hierarchically decomposable graph and H1, ⋯, Hl be its minimal source (resp. sink) subgraphs. A vertex v∈G is called a *forward* (resp. *backward*) *influencer* if v∈∪iHi and *v* is called *forward* (resp. *backward*) *influenced* if v∈G\∪iHi.

## Notation

We will use *A* to represent the weighted adjacency matrix of a simple positively weighted graph and we will denote its entries by aij. If there is no directed edge between *i* and *j* then we have aij=0 and if there is a directed edge from *i* to *j*, then aij is positive and represents the edge’s weight.

We define di=∑jaji to be the weighted in-degree of vertex *i* and d=(d1,⋯,dn) to be the weighted in-degree vector. The weighted in-degree Laplacian of a graph is defined to be the matrix L=diag(d)-A. For notational convenience we define M=LT, where LT is the transpose of *L*. Similarly we define δ to be the weighted out-degree vector and the out-degree Laplacian of a graph is the matrix Λ=diag(δ)-A.

## Hierarchical levels and hierarchical differences

In this section we introduce several, local and global, graph metrics. The notions of hierarchical levels and influence centrality are local metrics that can be used as vertex centrality/ranking measures. Forward hierarchical levels are a direct generalisation of trophic levels. We discuss the relation between trophic levels and hierarchical levels further in SM. Hierarchical levels can be computed on any positively weighted simple directed graph. The notions of democracy coefficient and hierarchical incoherence are global metrics that characterise the graph. The notions of influence centrality and democracy coefficient have explicit connections with the topology of the graph. In both cases we define two versions of the metrics, forward and backward, capturing the different notions of control and dependence. The backward metrics are equivalent to the forward versions applied to the transposed graph.

## Hierarchical levels

We now define the notions of hierarchical levels. Forward hierarchical levels are defined through the matrix *M* and backward hierarchical levels are defined through the matrix Λ. We will call the difference of forward and backward hierarchical levels simply hierarchical levels.

## Definition 3.1

Let *G* be a directed graph, *d* and δ be its in-degree and out-degree vectors respectively, *L* and Λ are the in-degree and out-degree Laplacian matrices respectively and M=LT. The vector of *forward hierarchical levels*, *g*, is

g:=argminx∈T‖x‖2, whereT:=argminx∈Rn‖Mx-d‖2.Similarly the vector of *backward hierarchical levels*, γ, is

γ:=argminx∈S‖x‖2, whereS:=argminx∈Rn‖Λx-δ‖2.Finally, we define the vector of *hierarchical levels* of *G* to be h=12(g-γ).

We note that by this definition we obtain g=M+d and γ=Λ+δ, where M+ denotes the Moore-Penrose inverse of the matrix *M*, see{{cite key="CR28" label="28." text="28."}}. Intuitively, forward hierarchical levels grade the vertices based on their distance from source subgraphs. Backward hierarchical levels rank the vertices based on their distance from sink subgraphs. They provide the perspectives of control and dependence respectively. Hierarchical levels take into account both perspectives and can be used to layout a graph in a way that reveals its overall hierarchical structure.

The computation of the varying hierarchical levels boils down to minimising a sum of squares, for which we have reliable and efficient algorithms available{{cite key="CR29" label="29." text="29."}}. By definition it is easy to see that the forward (resp. backward) hierarchical levels of a graph *G* are equal to the backward (resp. forward hierarchical) levels of GT, respectively. This means that the vector of hierarchical levels of GT is -h, where *h* is the vector of hierarchical levels of *G*.

Some simple examples are illustrated in Fig. 2. The *y* coordinate of a vertex corresponds to its hierarchical level. In Fig. 2a a directed 3-chain is shown. The forward and backward hierarchical levels of the vertices are (-1,0,1) and (1,0,-1), respectively. The hierarchical levels are (-1,0,1), which agrees with our intuition.

In the case of a directed 3-cycle, because of its symmetry we expect that all vertices will have the same hierarchical level 0. We break the symmetry of the 3-cycle in two ways. In Fig. 2b we set the weight of the edge 3→1 to be 1/2 and the rest of the weights equal to 1. This is halfway between a 3-chain and a 3-cycle. Intuitively, we expect that in this case vertex 1 should be lower than the rest. We find that the forward and backward hierarchical levels of the vertices are (-0.5,0,0.5) and (0.5,0,-0.5) respectively, which implies that the hierarchical levels are (-0.5,0,0.5).

The other way we break the 3-cycle’s symmetry is by adding another vertex, Fig. 2c. In this case the forward hierarchical differences of the 3-cycle do not change, only the hierarchical levels change. The forward hierarchical levels are (-0.25,-0.25,-0.25,0.75). However when we look at the backward hierarchical levels, we see that the vertices of the 3-cycle are not equivalent. The backward hierarchical levels are (2.25,1.25,0.25,-3.75), so the hierarchical levels are (-1.25,-0.75,-0.25,2.25).

The final example, Fig. 2d, is a strongly connected graph. Intuitively we expect that in a strongly connected graph, vertices with low in-degree and high out-degree will tend to have low hierarchical levels. However, the hierarchical level of a vertex is not a local property and it depends also on the closed paths that start and finish on the vertex. The forward hierarchical levels are (-0.783,-0.0333,-0.117,0.3,0.633) and the backward hierarchical levels are (0.725,0.607,0.336,-0.868,-0.8). The hierarchical levels of this graph are approximately (-0.754,-0.32,-0.226,0.584,0.717).

Additionally, because our measure can be applied to strongly connected graphs, this means it is applicable to undirected graphs but with a caveat. In the case of undirected graphs the adjacency matrix is symmetric and so the forward and backward hierarchical levels would be equal to each other. Consequently, the hierarchical levels would be zero. For an undirected graph we need to utilise only the forward hierarchical levels. Initial exploration shows that in the undirected scenario, where the density of the graph is greatest, the forward (resp. backward) hierarchical levels of vertices is greatest, compartmentalising the graph into core, gateway and peripheral divisions. Thus offering a potential method of detection of core-periphery structure{{cite key="CR30" doi="10.1137/120881683" label="30." text="30."}}.

## Hierarchical differences

Hierarchical levels assign a numerical label to each vertex. We can use their differences to assign a numerical label to each edge. We will see that the weighted mean of hierarchical differences is an important metric. This leads us to the following definition.

## Definition 3.2

The *forward*, respectively *backward, democracy coefficients* of a positively weighted simple directed graph *G* are defined to be

ηf(G):=1-Mean(FHD(G))respectivelyηb(G):=1-Mean(BHD(G)),where FHD(G)={gj-gi|aij>0,i,j∈G}, are the forward hierarchical differences and BHD(G)={γi-γj|aij>0,i,j∈G}, are the backward hierarchical differences. The mean is taken with respect to the edge weights.

Intuitively the democracy coefficient is a measure of how much the influencers of a graph are being influenced themselves. A low democracy coefficient means that there is minimal feedback between the influencer vertices, the vertices driving the dynamics, and the influenced vertices. Similarly to the trophic incoherence parameter we define the hierarchical incoherence parameter.

## Definition 3.3

The *forward*, respectively *backward, hierarchical incoherence parameters*, or just *forward (resp. backward) hierarchical incoherences*, of a directed graph *G* are defined to be

ρf(G)=Var(FHD(G))respectivelyρb(G)=Var(BHD(G)),where the variance is computed with respect to the edge weights.

The democracy coefficient together with the hierarchical incoherence for a given graph, give an insight to its topology. For a graph, high democracy coefficient and low hierarchical incoherence means that all its vertices have approximately the same hierarchical level; the graph is influenced by a large percentage of its vertices. On the other hand, low democracy coefficient and low hierarchical incoherence means that there are distinct hierarchical levels; the graph is controlled by a small percentage of its vertices. A graph is maximally hierarchical if both the democracy coefficient and the hierarchical incoherence are 0. This implies the vertices can be grouped in “layers”. All vertices in a layer have the same hierarchical level and hierarchical levels of two layers differ by an integer. Moreover, there can only be edges from one preceding layer to the layer succeeding it. Figure 2a, a directed chain, illustrates a prime example. This compares more favourably against other measures which need to alter the graphs in order to quantify hierarchy{{cite key="CR18" doi="10.1371/journal.pone.0190825" pmid="29381761" label="18." text="18."}}.

We refer back to Fig. 2 to give an intuitive feeling for how these global graph metrics characterise graph structures. In Fig. 2a both the forward and backward democracy coefficients and hierarchical incoherence parameters are 0. For Fig. 2b both the forward and backward democracy coefficients are 0.8 and hierarchical incoherence parameters are 0.6. In Fig. 2c the forward democracy coefficient is 0.75 and forward hierarchical incoherence parameter is 0.433. The backward democracy coefficient is 0 and backward hierarchical incoherence parameter is 2.12. Finally, in Fig. 2d the forward democracy coefficient is 0.729 and forward hierarchical incoherence parameter is 0.693. The backward democracy coefficient is 0.667 and backward hierarchical incoherence parameter is 0.885.

The democracy coefficient has more interesting connections with the topology of the graph. A useful property of the democracy coefficients is that if *G* is weakly connected, then we can calculate its forward (resp. backward) democracy coefficients by calculating only the hierarchical levels of its minimal source (resp. sink) subgraphs. This is stated and proven in SM.

## Lemma 3.4

*For a weakly connected directed graph*
*G*, ηf(G)≥0
*and*
ηb(G)≥0. *Moreover*, *G*
*is a simply forward influenced graph if and only if*
ηf(G)=0. *Similarly*, *G*
*is a simply backward influenced graph if and only if*ηb(G)=0.

## Lemma 3.5

*If*
*G*
*is a balanced graph, i.e. for any vertex its in-degree equals its out-degree, then*
ηf(G)=ηb(G)=1.

By consequence of the above definition, the democracy coefficient of an undirected graph is 1. We conjecture that the democracy coefficient has also the following properties.

## Conjecture 3.6

*Let*
*G*
*be a weakly connected directed graph. Then the following are true*:

ηf(G)≤1
*and*
ηb(G)≤1.

ηf(G)=ηb(G)=1
*if and only if the graph is balanced*.

If the above upper bounds are correct, then the total weight of edges in the forward (resp. backward) influenced subgraph bounds the forward (resp. backward) democracy coefficient and the converse. We would get η(G)≤1-m/n and m≤n(1-η(G)), where *m* is the sum of weights of all edges in the simply forward (resp. backward) influenced subgraph and *n* is the total weight of all edges in *G*. Furthermore, the hierarchical differences can be used to define a new graph centrality measure.

## Definition 3.7

The *forward* respectively *(backward) influence centrality* of vertex *j* of a positively weighted simple directed graph *G* are respectively defined to be

ηf(G,j)=1-Mean(FHD(G,j))respectivelyηb(G,j)=1-Mean(BHD(G,j)),where FHD(G,j)={gj-gi|aij>0,i∈G}, BHD(G,j)={γi-γj|aij>0,i∈G} and the mean was taken with respect to the edge weights with the convention that the mean of the empty set is 0.

Influence centrality can be used to characterise a vertex as an influencer or not. If the influence centrality of a vertex is positive, then the vertex is an influencer.

## Lemma 3.8

*Let*
*G*
*be a positively weighted, weakly connected, directed graph and*
i∈G. *Then for any vertex*
*i*, ηf(G,i)≥0, ηb(G,i)≥0
*and*
*i*
*is forward (resp. backward) influenced if and only if*
ηf(G,i)=0
*(resp*. ηb(G,i)=0).

Moreover, there exist i∈G such that ηf(G,i)>0 and ηb(G,i)>0, if and only if *G* is strongly connected.

This offers an explanation of the meaning of influence centrality. Alternatively, we can view it as the amount by which we need to change the degree vector of a graph in order to make *g* the satisfy the linear equation in its definition. More precisely, if *e* is the vector of forward influence centralities, then it is true that Mg=d⊛(1-e), where ⊛ is the element-wise product. A similar relation holds for the backward influence centrality, see the SM for more details.

In strongly connected graphs, influence centralities can be related to the stationary distribution of a random walk.

## Lemma 3.9

*Let*
*G*
*be a strongly connected graph*, Δ
*be its weighted out-degree diagonal matrix,*
ϵ
*be the vector of backward influence centrality of*
*G*
*and let*
π
*be the stationary distribution of a random walk on*
*G*. *Then*
π=Δ2ϵ/‖Δ2ϵ‖1.

In the above lemma we assumed that at each step the random walker chooses randomly an out-edge with probability proportional to that edge’s weight. If the graph is weakly connected, then a random walker on it will eventually be trapped in a minimal sink subgraph. This means that we can apply Lemma 3.9 on the minimal sink subgraph and get the stationary distribution of the random walk there. Moreover, it is easy to see that all vertices with 0 backward influence centrality are transient states for the random walk. The relationship with random walks is further discussed in the SM.

This new graph centrality measure is able to determine the vertices with non-zero influence centrality and hence those that drive the asymptotic dynamics of all vertices in the graph. We note that the hierarchical level of influencer vertices differ depending on their position and their connection to the rest of graph. By further studying the profile of influence centralities and the democracy coefficient one could develop a control profile/signature for graphs and use it as a comparison of controllability across different graph structures. Ruths et al{{cite key="CR31" doi="10.1126/science.1242063" pmid="24653036" label="31." text="31."}} have answered this by using the degree distribution of a graph and degree properties of a vertex. We believe that influence centrality and hierarchical levels could produce a more accurate representation of the control properties of a complex graph.

## Illustration

We now illustrate an example of the utility of our framework in economics where the concepts of ’upstreamness’ and ’downstreamness’ of industries in production chains are used to study economic output. This is modelled by a complex directed graph of vertices which represent economic sectors and edges which represent the transfer of value between the sectors, in the form of goods and/or services{{cite key="CR32" doi="10.1073/pnas.2106031118" pmid="34949713" label="32." text="32."}}. The edges are weighted by the total monetary value of these transactions. This methodology was inspired by trophic analysis of food webs. In this case the trophic level of a vertex is called its *downstreamness* or its *output multiplier*. Hierarchical levels takes into account both the forward and backward ranking, thus incorporating the notions of demand and supply into its ranking. This is an interesting application for our methodology because the graphs are typically not simply forward influenced, since virtually every sector interacts with every other sector.

We have visualised the most significant sectors of the US and Saudi Arabia economies, Fig. 3. The choice of countries is due to the fact that their economies have significant structural differences. This data was constructed from the OECD Input-Output tables. The vertical position of each vertex corresponds to its hierarchical level. We have also computed the forward and backward influence centralities of these sectors, Fig. 4.

The forward influence centrality (FIC) of a vertex measures the extent in which the vertex functions as a source of the graph. We see that almost every sector of the US economy has positive FIC. The only exception is the Healthcare/Socialwork sector. In contrast only a handful of sectors of the Saudi Arabian economy have positive FIC. As a result, the forward democracy coefficient of the US graph is 0.502 and the forward democracy coefficient of the Saudi graph is 0.09. This means that in the US economy, there are more sectors which add value and that even though there exists a general direction to the flow of value, there is a lot of feedback. In contrast, in the Saudi economy a few sectors add value and most function as an intermediate, by transferring value between other sectors. This is also reflected in Fig. 3, where we see that the vertices in the US graph accumulate in the bottom of the figure, whereas in the Saudi graph accumulate in the middle.

It is interesting to note that in the US economy the vertex with the lowest hierarchical level is education, however the vertex with the highest FIC is Finance/Insurance. However, further investigation is needed before we can discuss the reasons for this discrepancy as well as the relative importance of these sectors in the economy. It is also interesting to note that the vertex with the lowest hierarchical level and the highest FIC in the Saudi graph is Finance/Insurance and not energy extraction as the authors expected. This raises interesting questions about the importance of the Finance/Insurance in energy extraction, however this question further investigation too.

The backward hierarchical structure of the two graphs is much more similar. Both have a single vertex that acts as a sink. That is Healthcare/Socialwork in the case of US and Education in the case of Saudi Arabia. The backward democracy coefficient for both graphs is virtually 0. This means that there is minimal feedback between the sink and the rest of the graph. This is also apparent in Fig. 4 where we see the BICs of all but one sectors in both graphs vanish. This raises an interesting question about the similarities between the function of the Healthcare/Socialwork sector in the US economy and the function of the Education sector in the Saudi economy, however this is beyond the scope of the current article.

We see that the Graph Hierarchy framework shines new light on exploring the links between economic sectors and their role in economic performance; it provides new information that needs to be studied further in determining which industries are crucial to driving economic performance.

## Related work

There has been prior research which attempted to tackle the hierarchical nature of complex graphs as mentioned in the introduction. Some attempts can treat only unweighted graphs{{cite key="CR6" label="6." text="6."}},{{cite key="CR15" doi="10.1073/pnas.1300832110" pmid="23898177" label="15." text="15."}}. Others define only a global hierarchical coefficient{{cite key="CR33" doi="10.1002/cplx.20368" label="33." text="33."}}. There are some approaches with a similar stratagem that have attempted to quantify hierarchy by generalising trophic analysis, see{{cite key="CR34" doi="10.1098/rsos.201138" pmid="33047061" label="34." text="34."}} and{{cite key="CR35" doi="10.1007/s41109-019-0202-8" label="35." text="35."}}. These approaches however cannot differentiate vertices in the same strongly connected component and they do not have any explicit links to the topology of the graph. There is definite scope for further study and an initial direction to explore is shown in{{cite key="CR36" doi="10.1080/15427951.2012.708890" label="36." text="36."}}. Additionally, random walks have been used to provide a hierarchical analysis of complex graphs, further strengthening the connection between random walk theory and Graph Hierarchy{{cite key="CR37" doi="10.1038/srep17994" pmid="26657012" label="37." text="37."}}.

The pseduoinverse of the Laplacian matrix has been used to calculate nodal spreading capacity{{cite key="CR38" doi="10.1103/PhysRevE.96.032311" pmid="29346956" label="38." text="38."}} and topological centrality{{cite key="CR39" doi="10.1016/j.physa.2013.04.013" label="39." text="39."}}. A significant computational complexity advantage is present in our approach as the underlying computational algorithm does not calculate the pseudoinverse, but rather the product of the pseudoinverse with the degree vector. This makes the algorithm memory efficient as well as offering a significant time complexity advantage by utilising efficient convex optimisation algorithms. The time complexity depends on the sparsity of the graph and if the graph is sparse, like most real world graphs are, then complexity approaches *O*(*N*) in the number of vertices. The complexity in the worst case scenario occurs when the graph is dense and is ∼O(N3). This compares favourably with other approaches quantifying the hierarchical nature of graphs which provide less information, see{{cite key="CR14" doi="10.1080/15427951.2011.604284" label="14." text="14."}},{{cite key="CR16" doi="10.1371/journal.pone.0033799" pmid="22470477" label="16." text="16."}} and{{cite key="CR18" doi="10.1371/journal.pone.0190825" pmid="29381761" label="18." text="18."}}. Additionally in the SM we compare it against popular centrality metrics for further context.

Additionally, graph study is typically classified into three levels:

*Microscopic* constitutes the study of individual vertices to understand their behaviour. Degree or centrality measures are typically used. Hierarchical level and influence centrality provide this level of granular analysis.

*Mesoscopic* concerns the study of groups or community structure. At this level it is interesting to study the interaction of vertices over short distances or classification of vertices. Hierarchical differences could provide this classification via a functional clustering algorithm. Vertices within an integer hierarchical difference of each other belong to the same functional module in the graph, simultaneously addressing the order hierarchy question.

*Macroscopic* classifies the global structure of the graph. Typically relevant parameters are average degree, average path length and average clustering coefficient. Hierarchical incoherence and democracy coefficient provide relevant parameters characterising the graph on the global scale.

Graph Hierarchy provides all this analysis within one coherent and comprehensive framework, a huge advantage over other approaches attempting to quantify hierarchy within complex graphs. Furthermore, within this construct we have laid the groundwork for a novel approach to controllability of complex graphs with the new metrics of influence centrality and democracy coefficient.

Graph Hierarchy generates an intriguing relationship with normality{{cite key="CR40" doi="10.1126/sciadv.aau9403" pmid="30547090" label="40." text="40."}}. In the case of an undirected graph, the adjacency matrix is symmetric and hence no deviation from normality, but this is not true for a directed graph. There is clearly a strong correlation between trophic incoherence and the non-normality of the adjacency matrix{{cite key="CR41" label="41." text="41."}} and so the relationship with hierarchical incoherence requires further investigation. How these two impact the dynamics of a graph process and hence the stability requires further study. We note that the advantage of the hierarchical approach is that it has both a microscopic lens as well as a macroscopic one.

## Contagion dynamics

As an application, we look at contagion dynamics on directed graphs. We used a simple Susceptible-Infected-Susceptible epidemic model{{cite key="CR42" doi="10.1103/RevModPhys.87.925" label="42." text="42."}}. Following{{cite key="CR24" doi="10.1063/1.4953160" pmid="27368799" label="24." text="24."}}, we define the probability that vertex *i* is infected at time t+1 to be

P(iis infected at timet+1)=fi(t)a,where fi(t) is the fraction of *i*’s in-neighbours which are infected at time *t* and α is a positive parameter that controls the infection rate. The smaller α is, the easier it is for a vertex to be infected. We show that the forward hierarchical incoherence parameter has the same predicting ability as the trophic incoherence parameter on graphs whenever both can be defined, however the new generalisation can be used in more general settings.

## Graph generation

We generate graphs using a version of the *preferential preying model* (PPM), introduced in{{cite key="CR22" doi="10.1073/pnas.1409077111" pmid="25468963" label="22." text="22."}}, modified to not have source vertices. We call this model *non-source preferential preying model* (NSPPM). This modification creates graphs which are not simply forward influenced because they lack source vertices, but which are similar to PPM graphs. In SM we give the algorithms for generating both PPM and NSPPM graphs. Both models have a temperature parameter, *T*, which controls how hierarchical they are. Low temperature creates graphs with low hierarchical incoherence. High temperature creates graphs which have high hierarchical incoherence, that are similar to Erdös-Rényi graphs. In SM we also show that on PPM graphs the trophic incoherence parameter and the forward hierarchical incoherence parameter agree.

## Monte Carlo simulations

We ran Monte Carlo simulations using NSPPM graphs with 500 total vertices and 2500 edges with varying *T*. We start the simulation by infecting the 25 vertices with the lowest hierarchical levels and measure the incidence of the infection, i.e. the proportion of vertices that have been infected at least once. Then we run the simulation until either incidence becomes 1 or there is no infected vertex left or time step 1000 has been reached. The graph size was restricted by the complexity of the SIS model. The time needed for the computation of the graphs’ hierarchical structure was negligible, see SM for more information.

We observed that NSPPM graphs can be broken down into two categories based on the democracy coefficient. Graphs with democracy coefficient less than 20/2500 have a few small forward influencing subgraphs which start infected and stay infected forever. This means that depending on α either everything becomes infected or the algorithm times out. Graphs with democracy coefficient greater than 20/2500 tend to have bigger forward influencing subgraphs which do not stay infected. The two types of graphs exhibit different dynamical behaviour and we are able to identify this based only on the democracy coefficient. We discuss this in more detail in SM.

In Fig. 5 we show the average incidence for graphs with democracy coefficient 20/2500. Since we cannot choose values for the hierarchical incoherence, the average is taken over small intervals. We see that if α≤1 or smaller then the average incidence is almost 1, which means that every vertex becomes infected at least once. When α>1, then incidence depends on the hierarchical incoherence of the graph. As expected, lower hierarchical incoherence corresponds to higher incidence. This means that we can use the information from the hierarchical structure of the graph and the parameter of the infection and predict the expected incidence without the need of simulations.

## Conclusion and future work

We have generalised the previous notions of trophic levels and coherence such that a trophic analysis can be applied to any simple graph, whether it be directed or undirected. The trophic approach has been previously applied to complex systems, particularly ecology, but with enforced restrictions that trophic analysis induces. Examples beyond the list given in the introduction, where our newly developed generalisation could advance previous work, include financial markets{{cite key="CR43" doi="10.1103/PhysRevE.100.032307" pmid="31639997" label="43." text="43."}} and water distribution networks{{cite key="CR44" doi="10.1061/(ASCE)WR.1943-5452.0001231" label="44." text="44."}}. This now enables some key questions concerning graph dynamics to be answered in a novel way: What is the resilience and robustness of a graph and how does it adapt under failure or attack? How does the topology of a graph affects its dynamics? How is the critical component of a graph determined when a flow is spreading across the structure and how does it rewire or redistribute flow under changing conditions?

Finally, we have developed open source Python and Julia packages, named GraphHierarchy, for researchers to easily apply these methods to a myriad of domains. We see this being extensively applicable as the graph abstraction is widespread in the analysis of complex systems. As such the potential of this approach to advance the study of the interplay between graph topology and dynamics is immense and leaves plenty of room for future work and collaboration.

## Supplementary Information

Supplementary Information.

## Acknowledgements

The authors would like to express their gratitude to Robert MacKay for his invaluable advice and showing their approach to the subject. CS also gratefully acknowledges funding from the UK Engineering and Physical Sciences Research Council under the EPSRC Centre for Doctoral Training in Urban Science (EPSRC grant no. EP/L016400/1).

## Author contributions

The idea of hierarchical levels was conceived by C.S. and developed by G.M. & C.S. The claims were proved by G.M. The dynamics was simulated by G.M. G.M. & C.S. wrote the paper. W.G. & S.J. provided guidance.

## Competing interests

The authors declare no competing interests.

## Footnotes

**Publisher's note**

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

## Contributor Information

Giannis Moutsinas, Email: giannis.moutsinas@gmail.com.

Choudhry Shuaib, Email: Choudhry.Shuaib@warwick.ac.uk.

## Supplementary Information

The online version contains supplementary material available at 10.1038/s41598-021-93161-4.

## References

Newman ME. The structure and function of complex networks. SIAM Rev. 2003;45:167–256. doi: 10.1137/S003614450342480.2.Watts DJ, Strogatz SH. Collective dynamics of small-world networks. Nature. 1998;393:440. doi: 10.1038/30918.3.Barrat A, Barthelemy M, Vespignani A. Dynamical Processes on Complex Networks. Cambridge: Cambridge University Press; 2008.4.Bassett DS, Sporns O. Network neuroscience. Nat. Neurosci. 2017;20:353. doi: 10.1038/nn.4502.5.Antràs P, Chor D, Fally T, Hillberry R. Measuring the upstreamness of production and trade flows. Am. Econ. Rev. 2012;102:412–16. doi: 10.1257/aer.102.3.412.6.Krackhardt D. Computational Organization Theory. New York: Psychology Press; 2014. Graph theoretical dimensions of informal organizations; pp. 107–130.7.Batty M, Longley P. Fractal cities: a geometry of form and function. Academic press; 1994.8.Vázquez A, Pastor-Satorras R, Vespignani A. Large-scale topological and dynamical properties of the internet. Phys. Rev. E. 2002;65:0066130. doi: 10.1103/PhysRevE.65.066130.9.Csermely P, Korcsmáros T, Kiss HJ, London G, Nussinov R. Structure and dynamics of molecular networks: A novel paradigm of drug discovery: A comprehensive review. Pharmacol. Ther. 2013;138:333–408. doi: 10.1016/j.pharmthera.2013.01.016.10.Cheng C, et al. An approach for determining and measuring network hierarchy applied to comparing the phosphorylome and the regulome. Genome Biol. 2015;16:63. doi: 10.1186/s13059-015-0624-2.11.Ravasz E, Somera AL, Mongru DA, Oltvai ZN, Barabási AL. Hierarchical organization of modularity in metabolic networks. Science. 2002;297:1551–1555. doi: 10.1126/science.1073374.12.Gerstein MB, et al. Architecture of the human regulatory network derived from encode data. Nature. 2012;489:91–100. doi: 10.1038/nature11245.13.Ravasz E, Barabási A-L. Hierarchical organization in complex networks. Phys. Rev. E. 2003;67:026112. doi: 10.1103/PhysRevE.67.026112.14.Crofts JJ, Higham DJ. Googling the brain: Discovering hierarchical and asymmetric network structures, with applications in neuroscience. Internet Math. 2011;7:233–254. doi: 10.1080/15427951.2011.604284.15.Corominas-Murtra B, Goñi J, Solé RV, Rodríguez-Caso C. On the origins of hierarchy in complex networks. Proc. Natl. Acad. Sci. 2013;110:13316–13321. doi: 10.1073/pnas.1300832110.16.Mones E, Vicsek L, Vicsek T. Hierarchy measure for complex networks. PLoS ONE. 2012;7:e33799. doi: 10.1371/journal.pone.0033799.17.Trusina A, Maslov S, Minnhagen P, Sneppen K. Hierarchy measures in complex networks. Phys. Rev. Lett. 2004;92:178702. doi: 10.1103/PhysRevLett.92.178702.18.Coscia M. Using arborescences to estimate hierarchicalness in directed complex networks. PloS ONE. 2018;13:e0190825. doi: 10.1371/journal.pone.0190825.19.Dunne JA, Williams RJ, Martinez ND. Network structure and robustness of marine food webs. Mar. Ecol. Progr. Ser. 2004;273:291–302. doi: 10.3354/meps273291.20.Ings TC, et al. Ecological networks-beyond food webs. J. Anim. Ecol. 2009;78:253–269. doi: 10.1111/j.1365-2656.2008.01460.x.21.Levine S. Several measures of trophic structure applicable to complex food webs. J. Theor. Biol. 1980;83:195–207. doi: 10.1016/0022-5193(80)90288-X.22.Johnson S, Domínguez-García V, Donetti L, Muñoz MA. Trophic coherence determines food-web stability. Proc. Natl. Acad. Sci. USA. 2014;111:17923–17928. doi: 10.1073/pnas.1409077111.23.Johnson S, Jones NS. Looplessness in networks is linked to trophic coherence. Proc. Natl. Acad. Sci. USA. 2017;114:5618–5623. doi: 10.1073/pnas.1613786114.24.Klaise J, Johnson S. From neurons to epidemics: How trophic coherence affects spreading processes. Chaos. 2016;26:065310. doi: 10.1063/1.4953160.25.Pagani A, et al. Resilience or robustness: Identifying topological vulnerabilities in rail networks. R. Soc. Open Sci. 2019;6:181301. doi: 10.1098/rsos.181301.26.Liu Y-Y, Slotine J-J, Barabási A-L. Controllability of complex networks. Nature. 2011;473:167–173. doi: 10.1038/nature10011.27.Wright EA, Yoon S, Ferreira AL, Mendes JF, Goltsev AV. The central role of peripheral nodes in directed network dynamics. Sci. Rep. 2019;9:1–11. doi: 10.1038/s41598-019-49537-8.28.Penrose R. Mathematical Proceedings of the Cambridge Philosophical Society. Cambridge University Press; 1956. On best approximate solutions of linear matrix equations; pp. 17–19.29.Nesterov Y, Nemirovskii A. Interior-point polynomial algorithms in convex programming. SIAM; 1994.30.Rombach MP, Porter MA, Fowler JH, Mucha PJ. Core-periphery structure in networks. SIAM J. Appl. Math. 2014;74:167–190. doi: 10.1137/120881683.31.Ruths J, Ruths D. Control profiles of complex networks. Science. 2014;343:1373–1376. doi: 10.1126/science.1242063.32.arXiv preprintarXiv:1810.0777433.Luo J, Magee CL. Detecting evolving patterns of self-organizing networks by flow hierarchy measurement. Complexity. 2011;16:53–61. doi: 10.1002/cplx.20368.34.MacKay R, Johnson S, Sansom B. How directed is a directed network? R. Soc. Open Sci. 2020;7:201138. doi: 10.1098/rsos.201138.35.Kichikawa Y, Iyetomi H, Iino T, Inoue H. Community structure based on circular flow in a large-scale transaction network. Appl. Netw. Sci. 2019;4:92. doi: 10.1007/s41109-019-0202-8.36.Li Y, Zhang Z-L. Digraph Laplacian and the degree of asymmetry. Internet Math. 2012;8:381–401. doi: 10.1080/15427951.2012.708890.37.Czégel D, Palla G. Random walk hierarchy measure: What is more hierarchical, a chain, a tree or a star? Sci. Rep. 2015;5:17994. doi: 10.1038/srep17994.38.Van Mieghem P, Devriendt K, Cetinay H. Pseudoinverse of the Laplacian and best spreader node in a network. Phys. Rev. E. 2017;96:032311. doi: 10.1103/PhysRevE.96.032311.39.Ranjan G, Zhang Z-L. Geometry of complex networks and topological centrality. Physica A. 2013;392:3833–3845. doi: 10.1016/j.physa.2013.04.013.40.Asllani M, Lambiotte R, Carletti T. Structure and dynamical behavior of non-normal networks. Sci. Adv. 2018;4:eaau9403. doi: 10.1126/sciadv.aau9403.41.Johnson S. Digraphs are different: Why directionality matters in complex systems. J. Phys. 2020;1:015003.42.Pastor-Satorras R, Castellano C, Van Mieghem P, Vespignani A. Epidemic processes in complex networks. Rev. Mod. Phys. 2015;87:925. doi: 10.1103/RevModPhys.87.925.43.Moran J, Bouchaud J-P. Mays instability in large economies. Phys. Rev. E. 2019;100:032307. doi: 10.1103/PhysRevE.100.032307.44.Pagani A, Meng F, Fu G, Musolesi M, Guo W. Quantifying resilience via multiscale feedback loops in water distribution networks. J. Water Resour. Plan. Manag. 2020;146:04020039. doi: 10.1061/(ASCE)WR.1943-5452.0001231.

## Associated Data

## Supplementary Materials

Supplementary Information.

## Bibliography

- {{cite key="CR1" doi="10.1137/S003614450342480" label="1." text="1."}}  (2003). Newman ME. The structure and function of complex networks. SIAM Rev. 2003;45:167–256. doi: 10.1137/S003614450342480.
- {{cite key="CR2" doi="10.1038/30918" pmid="9623998" label="2." text="2."}}  (1998). Watts DJ, Strogatz SH. Collective dynamics of small-world networks. Nature. 1998;393:440. doi: 10.1038/30918.
- {{cite key="CR3" label="3." text="3."}}  (2008). Barrat A, Barthelemy M, Vespignani A. Dynamical Processes on Complex Networks. Cambridge: Cambridge University Press; 2008.
- {{cite key="CR4" doi="10.1038/nn.4502" pmid="28230844" label="4." text="4."}}  (2017). Bassett DS, Sporns O. Network neuroscience. Nat. Neurosci. 2017;20:353. doi: 10.1038/nn.4502.
- {{cite key="CR5" doi="10.1257/aer.102.3.412" label="5." text="5."}}  (2012). Antràs P, Chor D, Fally T, Hillberry R. Measuring the upstreamness of production and trade flows. Am. Econ. Rev. 2012;102:412–16. doi: 10.1257/aer.102.3.412.
- {{cite key="CR6" label="6." text="6."}}  (2014). Krackhardt D. Computational Organization Theory. New York: Psychology Press; 2014. Graph theoretical dimensions of informal organizations; pp. 107–130.
- {{cite key="CR7" label="7." text="7."}}  (1994). Batty M, Longley P. Fractal cities: a geometry of form and function. Academic press; 1994.
- {{cite key="CR8" doi="10.1103/PhysRevE.65.066130" pmid="12188806" label="8." text="8."}}  (2002). Vázquez A, Pastor-Satorras R, Vespignani A. Large-scale topological and dynamical properties of the internet. Phys. Rev. E. 2002;65:0066130. doi: 10.1103/PhysRevE.65.066130.
- {{cite key="CR9" doi="10.1016/j.pharmthera.2013.01.016" pmid="23384594" label="9." text="9."}}  (2013). Csermely P, Korcsmáros T, Kiss HJ, London G, Nussinov R. Structure and dynamics of molecular networks: A novel paradigm of drug discovery: A comprehensive review. Pharmacol. Ther. 2013;138:333–408. doi: 10.1016/j.pharmthera.2013.01.016.
- {{cite key="CR10" doi="10.1186/s13059-015-0624-2" pmid="25880651" label="10." text="10."}}  (2015). Cheng C, et al. An approach for determining and measuring network hierarchy applied to comparing the phosphorylome and the regulome. Genome Biol. 2015;16:63. doi: 10.1186/s13059-015-0624-2.
- {{cite key="CR11" doi="10.1126/science.1073374" pmid="12202830" label="11." text="11."}}  (2002). Ravasz E, Somera AL, Mongru DA, Oltvai ZN, Barabási AL. Hierarchical organization of modularity in metabolic networks. Science. 2002;297:1551–1555. doi: 10.1126/science.1073374.
- {{cite key="CR12" doi="10.1038/nature11245" pmid="22955619" label="12." text="12."}}  (2012). Gerstein MB, et al. Architecture of the human regulatory network derived from encode data. Nature. 2012;489:91–100. doi: 10.1038/nature11245.
- {{cite key="CR13" doi="10.1103/PhysRevE.67.026112" pmid="12636753" label="13." text="13."}}  (2003). Ravasz E, Barabási A-L. Hierarchical organization in complex networks. Phys. Rev. E. 2003;67:026112. doi: 10.1103/PhysRevE.67.026112.
- {{cite key="CR14" doi="10.1080/15427951.2011.604284" label="14." text="14."}}  (2011). Crofts JJ, Higham DJ. Googling the brain: Discovering hierarchical and asymmetric network structures, with applications in neuroscience. Internet Math. 2011;7:233–254. doi: 10.1080/15427951.2011.604284.
- {{cite key="CR15" doi="10.1073/pnas.1300832110" pmid="23898177" label="15." text="15."}}  (2013). Corominas-Murtra B, Goñi J, Solé RV, Rodríguez-Caso C. On the origins of hierarchy in complex networks. Proc. Natl. Acad. Sci. 2013;110:13316–13321. doi: 10.1073/pnas.1300832110.
- {{cite key="CR16" doi="10.1371/journal.pone.0033799" pmid="22470477" label="16." text="16."}}  (2012). Mones E, Vicsek L, Vicsek T. Hierarchy measure for complex networks. PLoS ONE. 2012;7:e33799. doi: 10.1371/journal.pone.0033799.
- {{cite key="CR17" doi="10.1103/PhysRevLett.92.178702" pmid="15169201" label="17." text="17."}}  (2004). Trusina A, Maslov S, Minnhagen P, Sneppen K. Hierarchy measures in complex networks. Phys. Rev. Lett. 2004;92:178702. doi: 10.1103/PhysRevLett.92.178702.
- {{cite key="CR18" doi="10.1371/journal.pone.0190825" pmid="29381761" label="18." text="18."}}  (2018). Coscia M. Using arborescences to estimate hierarchicalness in directed complex networks. PloS ONE. 2018;13:e0190825. doi: 10.1371/journal.pone.0190825.
- {{cite key="CR19" doi="10.3354/meps273291" label="19." text="19."}}  (2004). Dunne JA, Williams RJ, Martinez ND. Network structure and robustness of marine food webs. Mar. Ecol. Progr. Ser. 2004;273:291–302. doi: 10.3354/meps273291.
- {{cite key="CR20" doi="10.1111/j.1365-2656.2008.01460.x" pmid="19120606" label="20." text="20."}}  (2009). Ings TC, et al. Ecological networks-beyond food webs. J. Anim. Ecol. 2009;78:253–269. doi: 10.1111/j.1365-2656.2008.01460.x.
- {{cite key="CR21" doi="10.1016/0022-5193(80)90288-X" label="21." text="21."}}  (1980). Levine S. Several measures of trophic structure applicable to complex food webs. J. Theor. Biol. 1980;83:195–207. doi: 10.1016/0022-5193(80)90288-X.
- {{cite key="CR22" doi="10.1073/pnas.1409077111" pmid="25468963" label="22." text="22."}}  (2014). Johnson S, Domínguez-García V, Donetti L, Muñoz MA. Trophic coherence determines food-web stability. Proc. Natl. Acad. Sci. USA. 2014;111:17923–17928. doi: 10.1073/pnas.1409077111.
- {{cite key="CR23" doi="10.1073/pnas.1613786114" pmid="28512222" label="23." text="23."}}  (2017). Johnson S, Jones NS. Looplessness in networks is linked to trophic coherence. Proc. Natl. Acad. Sci. USA. 2017;114:5618–5623. doi: 10.1073/pnas.1613786114.
- {{cite key="CR24" doi="10.1063/1.4953160" pmid="27368799" label="24." text="24."}}  (2016). Klaise J, Johnson S. From neurons to epidemics: How trophic coherence affects spreading processes. Chaos. 2016;26:065310. doi: 10.1063/1.4953160.
- {{cite key="CR25" doi="10.1098/rsos.181301" pmid="30891266" label="25." text="25."}}  (2019). Pagani A, et al. Resilience or robustness: Identifying topological vulnerabilities in rail networks. R. Soc. Open Sci. 2019;6:181301. doi: 10.1098/rsos.181301.
- {{cite key="CR26" doi="10.1038/nature10011" pmid="21562557" label="26." text="26."}}  (2011). Liu Y-Y, Slotine J-J, Barabási A-L. Controllability of complex networks. Nature. 2011;473:167–173. doi: 10.1038/nature10011.
- {{cite key="CR27" doi="10.1038/s41598-019-49537-8" pmid="31511576" label="27." text="27."}}  (2019). Wright EA, Yoon S, Ferreira AL, Mendes JF, Goltsev AV. The central role of peripheral nodes in directed network dynamics. Sci. Rep. 2019;9:1–11. doi: 10.1038/s41598-019-49537-8.
- {{cite key="CR28" label="28." text="28."}}  (1956). Penrose R. Mathematical Proceedings of the Cambridge Philosophical Society. Cambridge University Press; 1956. On best approximate solutions of linear matrix equations; pp. 17–19.
- {{cite key="CR29" label="29." text="29."}}  (1994). Nesterov Y, Nemirovskii A. Interior-point polynomial algorithms in convex programming. SIAM; 1994.
- {{cite key="CR30" doi="10.1137/120881683" label="30." text="30."}}  (2014). Rombach MP, Porter MA, Fowler JH, Mucha PJ. Core-periphery structure in networks. SIAM J. Appl. Math. 2014;74:167–190. doi: 10.1137/120881683.
- {{cite key="CR31" doi="10.1126/science.1242063" pmid="24653036" label="31." text="31."}}  (2014). Ruths J, Ruths D. Control profiles of complex networks. Science. 2014;343:1373–1376. doi: 10.1126/science.1242063.
- {{cite key="CR32" doi="10.1073/pnas.2106031118" pmid="34949713" label="32." text="32."}}  (2018). McNerney, J., Savoie, C., Caravelli, F. & Farmer, J. D. How production networks amplify economic growth. arXiv preprintarXiv:1810.07774 (2018).
- {{cite key="CR33" doi="10.1002/cplx.20368" label="33." text="33."}}  (2011). Luo J, Magee CL. Detecting evolving patterns of self-organizing networks by flow hierarchy measurement. Complexity. 2011;16:53–61. doi: 10.1002/cplx.20368.
- {{cite key="CR34" doi="10.1098/rsos.201138" pmid="33047061" label="34." text="34."}}  (2020). MacKay R, Johnson S, Sansom B. How directed is a directed network? R. Soc. Open Sci. 2020;7:201138. doi: 10.1098/rsos.201138.
- {{cite key="CR35" doi="10.1007/s41109-019-0202-8" label="35." text="35."}}  (2019). Kichikawa Y, Iyetomi H, Iino T, Inoue H. Community structure based on circular flow in a large-scale transaction network. Appl. Netw. Sci. 2019;4:92. doi: 10.1007/s41109-019-0202-8.
- {{cite key="CR36" doi="10.1080/15427951.2012.708890" label="36." text="36."}}  (2012). Li Y, Zhang Z-L. Digraph Laplacian and the degree of asymmetry. Internet Math. 2012;8:381–401. doi: 10.1080/15427951.2012.708890.
- {{cite key="CR37" doi="10.1038/srep17994" pmid="26657012" label="37." text="37."}}  (2015). Czégel D, Palla G. Random walk hierarchy measure: What is more hierarchical, a chain, a tree or a star? Sci. Rep. 2015;5:17994. doi: 10.1038/srep17994.
- {{cite key="CR38" doi="10.1103/PhysRevE.96.032311" pmid="29346956" label="38." text="38."}}  (2017). Van Mieghem P, Devriendt K, Cetinay H. Pseudoinverse of the Laplacian and best spreader node in a network. Phys. Rev. E. 2017;96:032311. doi: 10.1103/PhysRevE.96.032311.
- {{cite key="CR39" doi="10.1016/j.physa.2013.04.013" label="39." text="39."}}  (2013). Ranjan G, Zhang Z-L. Geometry of complex networks and topological centrality. Physica A. 2013;392:3833–3845. doi: 10.1016/j.physa.2013.04.013.
- {{cite key="CR40" doi="10.1126/sciadv.aau9403" pmid="30547090" label="40." text="40."}}  (2018). Asllani M, Lambiotte R, Carletti T. Structure and dynamical behavior of non-normal networks. Sci. Adv. 2018;4:eaau9403. doi: 10.1126/sciadv.aau9403.
- {{cite key="CR41" label="41." text="41."}}  (2020). Johnson S. Digraphs are different: Why directionality matters in complex systems. J. Phys. 2020;1:015003.
- {{cite key="CR42" doi="10.1103/RevModPhys.87.925" label="42." text="42."}}  (2015). Pastor-Satorras R, Castellano C, Van Mieghem P, Vespignani A. Epidemic processes in complex networks. Rev. Mod. Phys. 2015;87:925. doi: 10.1103/RevModPhys.87.925.
- {{cite key="CR43" doi="10.1103/PhysRevE.100.032307" pmid="31639997" label="43." text="43."}}  (2019). Moran J, Bouchaud J-P. Mays instability in large economies. Phys. Rev. E. 2019;100:032307. doi: 10.1103/PhysRevE.100.032307.
- {{cite key="CR44" doi="10.1061/(ASCE)WR.1943-5452.0001231" label="44." text="44."}}  (2020). Pagani A, Meng F, Fu G, Musolesi M, Guo W. Quantifying resilience via multiscale feedback loops in water distribution networks. J. Water Resour. Plan. Manag. 2020;146:04020039. doi: 10.1061/(ASCE)WR.1943-5452.0001231.
