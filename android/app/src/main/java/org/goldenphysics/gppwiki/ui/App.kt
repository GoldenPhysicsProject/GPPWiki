package org.goldenphysics.gppwiki.ui

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextOverflow
import org.goldenphysics.gppwiki.data.WikiData

/**
 * Single-activity navigation with a hand-kept back stack. The graph of
 * screens is small and the app is fully offline, so no navigation
 * library is needed; the stack is just a list, and system back pops it.
 */
sealed interface Screen {
    data object Home : Screen
    data object Search : Screen
    data class Article(val slug: String) : Screen
    data class Module(val module: String) : Screen
    data class Topic(val topic: String) : Screen
    data class Graph(val slug: String) : Screen
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun GPPWikiApp(data: WikiData) {
    val backStack = remember { mutableStateListOf<Screen>(Screen.Home) }
    val current = backStack.last()

    fun navigate(screen: Screen) {
        if (backStack.last() != screen) backStack.add(screen)
    }
    fun goBack() {
        if (backStack.size > 1) backStack.removeAt(backStack.lastIndex)
    }
    fun goHome() {
        backStack.clear()
        backStack.add(Screen.Home)
    }

    BackHandler(enabled = backStack.size > 1) { goBack() }

    val title = when (current) {
        Screen.Home -> "GPPWiki"
        Screen.Search -> "Search"
        is Screen.Article -> data.entry(current.slug)?.title ?: "Article"
        is Screen.Module -> current.module.substringAfterLast('.')
        is Screen.Topic -> current.topic
        is Screen.Graph -> "Dependency graph"
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Text(
                        text = title,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                },
                navigationIcon = {
                    if (backStack.size > 1) {
                        IconButton(onClick = { goBack() }) {
                            Icon(
                                Icons.AutoMirrored.Filled.ArrowBack,
                                contentDescription = "Back"
                            )
                        }
                    }
                },
                actions = {
                    if (current != Screen.Search) {
                        IconButton(onClick = { navigate(Screen.Search) }) {
                            Icon(Icons.Filled.Search, contentDescription = "Search")
                        }
                    }
                    if (current != Screen.Home) {
                        IconButton(onClick = { goHome() }) {
                            Icon(Icons.Filled.Home, contentDescription = "Home")
                        }
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.background,
                    titleContentColor = MaterialTheme.colorScheme.onBackground
                )
            )
        }
    ) { padding ->
        androidx.compose.foundation.layout.Box(
            modifier = Modifier.padding(padding)
        ) {
            when (current) {
                Screen.Home -> HomeScreen(
                    data = data,
                    onOpenEntry = { navigate(Screen.Article(it)) },
                    onOpenTopic = { navigate(Screen.Topic(it)) },
                    onOpenModule = { navigate(Screen.Module(it)) },
                    onOpenSearch = { navigate(Screen.Search) }
                )
                Screen.Search -> SearchScreen(
                    data = data,
                    onOpenEntry = { navigate(Screen.Article(it)) }
                )
                is Screen.Article -> ArticleScreen(
                    data = data,
                    slug = current.slug,
                    onOpenEntry = { navigate(Screen.Article(it)) },
                    onOpenModule = { navigate(Screen.Module(it)) },
                    onOpenGraph = { navigate(Screen.Graph(it)) }
                )
                is Screen.Module -> ModuleScreen(
                    data = data,
                    moduleName = current.module,
                    onOpenEntry = { navigate(Screen.Article(it)) }
                )
                is Screen.Topic -> TopicScreen(
                    data = data,
                    topic = current.topic,
                    onOpenEntry = { navigate(Screen.Article(it)) }
                )
                is Screen.Graph -> GraphScreen(
                    data = data,
                    slug = current.slug,
                    onOpenEntry = { navigate(Screen.Article(it)) }
                )
            }
        }
    }
}
