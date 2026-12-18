package org.goldenphysics.gppwiki

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.goldenphysics.gppwiki.data.WikiData
import org.goldenphysics.gppwiki.data.WikiRepository
import org.goldenphysics.gppwiki.ui.GPPWikiApp
import org.goldenphysics.gppwiki.ui.GPPWikiTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            GPPWikiTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    var data by remember { mutableStateOf<WikiData?>(null) }
                    var loadFailed by remember { mutableStateOf(false) }

                    LaunchedEffect(Unit) {
                        // Parsing a few thousand entries is fast, but it
                        // still belongs off the main thread.
                        val loaded = withContext(Dispatchers.IO) {
                            runCatching { WikiRepository.load(applicationContext) }
                                .getOrNull()
                        }
                        if (loaded == null || loaded.entries.isEmpty()) {
                            loadFailed = true
                        } else {
                            data = loaded
                        }
                    }

                    when {
                        data != null -> GPPWikiApp(data!!)
                        loadFailed -> Box(
                            modifier = Modifier
                                .fillMaxSize()
                                .padding(24.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = "The bundled encyclopedia data could " +
                                    "not be read. Rebuild the app after " +
                                    "running tools/sync-data.sh.",
                                style = MaterialTheme.typography.bodyLarge
                            )
                        }
                        else -> Box(
                            modifier = Modifier.fillMaxSize(),
                            contentAlignment = Alignment.Center
                        ) {
                            CircularProgressIndicator()
                        }
                    }
                }
            }
        }
    }
}
